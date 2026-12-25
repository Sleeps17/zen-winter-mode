#!/usr/bin/env python3
"""Generate the SVG assets used by the Frosted Zen mod.

* snow-fine.svg / snow-soft.svg are transparent white snow tiles.
* sleigh.svg and santa-run.svg are full-colour animated sprite sheets.
"""
from __future__ import annotations

import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)


def fmt(value: float) -> str:
    return f"{value:.2f}".rstrip("0").rstrip(".")


# ---------------------------------------------------------------------------
# Snow tiles share a height so one transform can loop both seamlessly.
# ---------------------------------------------------------------------------
def _snowflakes(cx: float, cy: float, size: float) -> str:
    arms = []
    for k in range(3):
        angle = math.radians(60 * k)
        dx = math.cos(angle) * size
        dy = math.sin(angle) * size
        arms.append(
            f'<line x1="{fmt(cx - dx)}" y1="{fmt(cy - dy)}" '
            f'x2="{fmt(cx + dx)}" y2="{fmt(cy + dy)}"/>'
        )
        for sign in (-1, 1):
            bx = cx + dx * 0.6
            by = cy + dy * 0.6
            b_angle = angle + sign * math.radians(50)
            arms.append(
                f'<line x1="{fmt(bx)}" y1="{fmt(by)}" '
                f'x2="{fmt(bx + math.cos(b_angle) * size * 0.42)}" '
                f'y2="{fmt(by + math.sin(b_angle) * size * 0.42)}"/>'
            )
    return "".join(arms)


def snow_tile(width: int, count: int, seed: int, *, soft: bool) -> str:
    """Scatter white flakes, with occasional six-armed crystals."""
    rng = random.Random(seed)
    height = 320
    parts = []
    radii = (1.1, 1.4, 1.7, 2.0) if soft else (0.55, 0.75, 0.9, 1.1)
    for _ in range(count):
        x = rng.uniform(3, width - 3)
        y = rng.uniform(3, height - 3)
        radius = rng.choice(radii)
        opacity = rng.uniform(0.35, 0.72) if soft else rng.uniform(0.45, 0.96)
        parts.append(
            f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{fmt(radius)}" '
            f'fill-opacity="{fmt(opacity)}"/>'
        )
    if soft:
        # Six identical arms per crystal, rotated independently of nearby flakes.
        parts.append(
            '<defs><path id="arm" d="M0 0V-5M-1.6-3.8 0-2.5 1.6-3.8"/></defs>'
        )
        for x, y in ((78, 198), (274, 65), (401, 262)):
            parts.append(
                f'<g transform="translate({x} {y}) rotate({rng.randrange(60)}) '
                f'scale({fmt(rng.uniform(0.8, 1.2))})" fill="none" stroke="#fff" '
                'stroke-width="0.85" stroke-linecap="round" opacity="1">'
            )
            for angle in range(0, 360, 60):
                parts.append(f'<use href="#arm" transform="rotate({angle})"/>')
            parts.append('</g>')
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" fill="#fff">{"".join(parts)}</svg>'
    )


# ---------------------------------------------------------------------------
# Standalone snowflake icon (sidebar workspace indicator)
# ---------------------------------------------------------------------------
def make_snowflake_icon(size: int = 64) -> str:
    c = size / 2
    r = size * 0.38
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
        f'viewBox="0 0 {size} {size}"><g fill="none" stroke="#fff" '
        f'stroke-width="{fmt(size * 0.065)}" stroke-linecap="round">'
        f'{_snowflakes(c, c, r * 1.45)}</g>'
        f'<circle cx="{fmt(c)}" cy="{fmt(c)}" r="{fmt(size * 0.075)}" fill="#fff"/>'
        f"</svg>"
    )


# ---------------------------------------------------------------------------
# Sleigh with reindeer: 12-frame full-colour sprite sheet (frame 340 x 124)
# ---------------------------------------------------------------------------
FRAME_W, FRAME_H, SLEIGH_FRAMES = 340, 124, 12


def make_sleigh_sheet() -> str:
    frames: list[str] = []

    sleigh = """
    <g id="sleigh">
      <!-- runner -->
      <path d="M 10 102 C 36 112 88 113 124 106 C 142 103 158 102 170 102
               C 184 102 192 92 184 84 C 178 79 168 82 164 90"
            fill="none" stroke="#7a4b2a" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M 10 102 C 36 112 88 113 124 106" fill="none" stroke="#ffd166" stroke-width="1.6" stroke-linecap="round" opacity="0.9"/>
      <!-- supports -->
      <path d="M 34 100 L 34 86 M 104 104 L 104 90" fill="none" stroke="#7a4b2a" stroke-width="4" stroke-linecap="round"/>
      <!-- sleigh body -->
      <path d="M 24 92 C 26 72 38 58 58 56 C 78 54 100 60 122 64
               C 140 66 152 70 158 78 C 164 86 156 94 140 94 L 36 94 Z" fill="#d83a4f"/>
      <path d="M 27 90 C 30 73 41 61 59 59 C 80 57 100 63 122 67
               C 138 69 149 72 154 79" fill="none" stroke="#ffd166" stroke-width="3" stroke-linecap="round"/>
      <path d="M 38 93 L 139 93" fill="none" stroke="#a9243a" stroke-width="4" stroke-linecap="round"/>
      <!-- decorative scroll at the back -->
      <path d="M 40 58 C 30 48 28 36 40 32 C 48 30 52 38 46 43"
            fill="none" stroke="#ffd166" stroke-width="4.5" stroke-linecap="round"/>
      <!-- Santa: body -->
      <path d="M 74 60 C 74 48 86 40 100 40 C 114 40 126 48 126 62
               C 126 76 114 84 100 84 C 86 84 74 74 74 60 Z" fill="#d83a4f"/>
      <!-- belt -->
      <path d="M 76 68 C 90 75 110 75 124 68" fill="none" stroke="#2b2b33" stroke-width="5" stroke-linecap="round"/>
      <rect x="102" y="68" width="10" height="9" rx="2" fill="#ffd166" transform="rotate(8 107 72)"/>
      <!-- sack -->
      <path d="M 64 60 C 52 52 48 64 56 74 C 62 82 72 80 76 72 Z" fill="#8f5f35"/>
      <path d="M 64 59 C 62 55 64 52 67 53" fill="none" stroke="#ffd166" stroke-width="3" stroke-linecap="round"/>
      <!-- arm / mitten holding reins -->
      <path d="M 112 58 C 120 60 126 61 131 64" fill="none" stroke="#d83a4f" stroke-width="6" stroke-linecap="round"/>
      <path d="M 127 62 L 132 64" fill="none" stroke="#fff7ee" stroke-width="4.5" stroke-linecap="round"/>
      <circle cx="134" cy="65" r="4.6" fill="#f2c6a0"/>
      <!-- head -->
      <circle cx="103" cy="33" r="10.5" fill="#f2c6a0"/>
      <circle cx="109" cy="32" r="1.6" fill="#382537"/>
      <!-- beard -->
      <path d="M 105 36 C 113 36 119 40 118 47 C 116 55 108 58 102 54 C 98 51 97 44 100 39 Z" fill="#fff7ee"/>
      <!-- hat -->
      <path d="M 94 28 C 96 19 108 14 120 18 C 126 20 130 24 128 28
               C 122 25 112 25 105 29 C 101 31 97 31 94 28 Z" fill="#d83a4f"/>
      <path d="M 95 28 C 101 24 112 24 120 27" fill="none" stroke="#fff7ee" stroke-width="4" stroke-linecap="round"/>
      <path d="M 120 18 C 127 13 136 15 138 21 C 140 27 134 31 128 28"
            fill="#d83a4f"/>
      <circle cx="138" cy="21" r="4.6" fill="#fff7ee"/>
      <!-- coat trim -->
      <path d="M 82 80 C 94 87 112 88 124 80" fill="none" stroke="#fff7ee" stroke-width="4" stroke-linecap="round"/>
    </g>
    """

    deer = """
      <g id="buck">
        <path fill="#b87945" d="M1 55Q4 36 23 37Q50 42 65 34L82 23L91 31
          Q81 41 77 54Q72 71 49 67L25 65Q-2 75 1 55Z"/>
        <path fill="#f3c792" d="M16 62Q53 64 68 48L78 37Q79 67 52 68Z"/>
        <path d="M67 33Q66 44 79 48" stroke="#b82644" stroke-width="6" fill="none"/>
        <circle cx="78" cy="49" r="3.6" fill="#ffd367"/>
        <path d="M10 45Q-2 35-8 39Q-4 49 6 50Z" fill="#ffe1b9"/>
        <g fill="#ffe1b9"><circle cx="20" cy="44" r="2"/><circle cx="28" cy="48" r="1.6"/>
          <circle cx="35" cy="44" r="1.5"/></g>
      </g>
      <g id="head">
        <path d="M90 24Q82 10 67 7M79 12L75 4M85 17L87 7M95 22Q95 9 104 5M98 11L96 4M96 16L107 12"
          stroke="#89532e" stroke-width="3" stroke-linecap="round" fill="none"/>
        <path d="M85 27Q71 28 70 17Q82 16 85 27Z" fill="#a66436"/>
        <path d="M78 30Q87 12 103 23L117 31Q117 42 98 40Q85 40 78 30Z" fill="#c68a50"/>
        <path d="M99 35L114 29Q123 40 106 41L91 39Z" fill="#ffe1b9"/>
        <circle cx="98" cy="28" r="2.4" fill="#30202a"/>
        <circle cx="99" cy="27" r=".9" fill="white"/>
        <circle cx="116" cy="31" r="4.3" fill="#ff3349"/>
        <circle cx="115" cy="29" r="1.4" fill="#ffb5a4"/>
      </g>
    """

    for frame in range(SLEIGH_FRAMES):
        t = frame / SLEIGH_FRAMES * math.tau
        lift = 5 - 4 * math.cos(t)
        nod = 5 * math.sin(t - 0.6)

        def leg(front: bool, far: bool) -> str:
            # Stagger the pairs so the hind legs push off before the forelegs land.
            phase = t + (0.65 if far else 0) + (0 if front else 2.8)
            x, y = (64 if front else 15) + (4 if far else 0), 57
            upper = math.radians(47 * math.cos(phase) + (12 if front else -12))
            bend = 15 + 65 * (1 + math.sin(phase)) / 2
            lower = upper + math.radians(-bend if front else bend)
            knee_x = x + 15 * math.sin(upper)
            knee_y = y + 15 * math.cos(upper)
            hoof_x = knee_x + 16 * math.sin(lower)
            hoof_y = knee_y + 16 * math.cos(lower)
            color = "#75452e" if far else "#b87945"
            return (
                f'<path d="M{x} {y}L{fmt(knee_x)} {fmt(knee_y)}L{fmt(hoof_x)} {fmt(hoof_y)}" '
                f'fill="none" stroke="{color}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="M{fmt(hoof_x)} {fmt(hoof_y)}l3 1" stroke="#382832" '
                'stroke-width="5" stroke-linecap="round"/>'
            )

        frames.append(
            f'<g transform="translate({frame * FRAME_W} 0)">'
            '<use href="#sleigh"/>'
            f'<g transform="translate(207 {fmt(lift)})">'
            f'{leg(False, True)}{leg(True, True)}<use href="#buck"/>'
            f'{leg(False, False)}{leg(True, False)}'
            f'<use href="#head" transform="rotate({fmt(nod)} 85 30)"/></g>'
            f'<path d="M135 64Q192 {fmt(74 + lift)} 277 {fmt(42 + lift)}" '
            'fill="none" stroke="#ffda79" stroke-width="2"/></g>'
        )

    total_w = FRAME_W * SLEIGH_FRAMES
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{total_w}" height="{FRAME_H}" '
        f'viewBox="0 0 {total_w} {FRAME_H}"><defs>{sleigh}{deer}</defs>{"".join(frames)}</svg>'
    )


# ---------------------------------------------------------------------------
# Santa: walking and waving rows, each with eight 96px frames.
# ---------------------------------------------------------------------------
FRAME = 96
SANTA_FRAMES = 8


def make_santa_sheet() -> str:
    """Share the coat, face and sack across both sprite rows."""
    width = FRAME * SANTA_FRAMES
    parts = [f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{2 * FRAME}"
      viewBox="0 0 {width} {2 * FRAME}">
      <defs>
        <g id="coat">
          <path fill="#ad6136" d="M33 35Q13 35 12 56Q13 72 40 65L43 46Z"/>
          <path fill="#ffcc61" d="M31 38L25 29L35 32L40 28L38 39Z"/>
          <path fill="#b92343" d="M41 38Q28 44 29 69Q48 80 70 69Q71 46 61 39Z"/>
          <path fill="#ed3850" d="M43 40Q36 47 36 67Q53 74 70 68Q71 46 61 39Z"/>
          <path d="M32 58Q50 64 68 58" stroke="#30283c" stroke-width="6" fill="none"/>
          <rect x="53" y="57" width="9" height="7" rx="1" fill="#ffcc59"/>
          <path d="M31 69Q50 76 69 69" stroke="white" stroke-width="5" stroke-linecap="round" fill="none"/>
          <circle cx="53" cy="31" r="15" fill="#ffcca0"/>
          <path fill="#fffafa" d="M38 27Q33 49 56 54Q72 50 68 34Q57 39 48 34L43 27Z"/>
          <circle cx="51" cy="30" r="1.6" fill="#392436"/>
          <circle cx="62" cy="30" r="1.6" fill="#392436"/>
          <ellipse cx="57" cy="34" rx="4" ry="3" fill="#f5896c"/>
          <path d="M54 40Q58 44 62 39" stroke="#a7493a" stroke-width="1.7" fill="none"/>
          <path fill="#dd2745" d="M37 24Q45 13 27 21Q46-7 66 23Z"/>
          <path d="M37 24Q52 19 67 24" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>
          <circle cx="27" cy="21" r="5" fill="#fff"/>
        </g>
      </defs>"""]
    for row in range(2):
        for frame in range(SANTA_FRAMES):
            t = frame * math.tau / SANTA_FRAMES
            stride = math.sin(t)
            bob = 1.5 * abs(stride)
            parts.append(f'<g transform="translate({frame * FRAME} {row * FRAME})">')
            for side in (-1, 1):
                # The planted foot stays level while the other one swings forward.
                x = 48 + side * (4 + 11 * stride)
                y = 88 - 5 * max(0, side * math.cos(t))
                parts.append(
                    f'<path d="M{48 + side * 4} 66L{fmt(x)} {fmt(y)}" '
                    'stroke="#982642" stroke-width="9"/>'
                    f'<path d="M{fmt(x)} {fmt(y)}h7" stroke="#282637" '
                    'stroke-width="8" stroke-linecap="round"/>'
                )
            parts.append(f'<g transform="translate(0 {fmt(bob)})"><use href="#coat"/>')
            if row:
                elbow = "74 49"
                hand_x, hand_y = 80 + 6 * math.sin(t), 33 + 2 * math.sin(t)
            else:
                elbow = "67 54"
                hand_x, hand_y = 69 - 7 * stride, 62 - 2 * abs(stride)
            parts.append(
                f'<path d="M62 45L{elbow}L{fmt(hand_x)} {fmt(hand_y)}" '
                'fill="none" stroke="#ce2543" stroke-width="9" stroke-linejoin="round"/>'
                f'<circle cx="{fmt(hand_x)}" cy="{fmt(hand_y)}" r="5.5" fill="white"/>'
                '</g></g>'
            )
    return "".join(parts) + "</svg>"


def main() -> None:
    outputs = {
        "snow-fine.svg": snow_tile(320, 55, 1207, soft=False),
        "snow-soft.svg": snow_tile(480, 26, 2412, soft=True),
        "snowflake.svg": make_snowflake_icon(),
        "sleigh.svg": make_sleigh_sheet(),
        "santa-run.svg": make_santa_sheet(),
    }
    for name, svg in outputs.items():
        path = ASSETS / name
        path.write_text(svg + "\n", encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
