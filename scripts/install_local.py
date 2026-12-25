#!/usr/bin/env python3
"""Install Frosted Zen into a Zen profile as a local mod.

Safely merges the mod entry into <profile>/chrome/zen-themes.json (with a
backup) instead of overwriting other installed mods.

Usage:
    python3 scripts/install_local.py --profile /path/to/zen/profile
"""
from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MOD_ID = "frosted-zen"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--profile",
        required=True,
        help="Zen profile folder (about:support → Open Profile Folder)",
    )
    args = parser.parse_args()

    profile = Path(args.profile).expanduser().resolve()
    if not profile.is_dir():
        raise SystemExit(f"Profile folder not found: {profile}")
    if not (profile / "prefs.js").exists() and not (profile / "times.json").exists():
        raise SystemExit(
            f"{profile} does not look like a Firefox/Zen profile "
            "(no prefs.js or times.json)."
        )

    mod_dir = profile / "chrome" / "zen-themes" / MOD_ID
    mod_dir.mkdir(parents=True, exist_ok=True)
    for name in ("chrome.css", "preferences.json", "README.md"):
        shutil.copy2(ROOT / name, mod_dir / name)

    # Zen 1.28+ keeps the installed-mods database in the profile root.
    themes_file = profile / "zen-themes.json"

    mods: dict = {}
    if themes_file.exists():
        raw = themes_file.read_text(encoding="utf-8")
        if raw.strip():
            try:
                mods = json.loads(raw)
            except json.JSONDecodeError as exc:
                raise SystemExit(
                    f"Refusing to overwrite invalid JSON in {themes_file}: {exc}"
                ) from exc
        else:
            mods = {}

    if themes_file.exists():
        backup = themes_file.with_suffix(".json.bak")
        shutil.copy2(themes_file, backup)
        print(f"backup: {backup}")

    # Older versions of this installer wrote to chrome/zen-themes.json by
    # mistake. Clean up that stray file only if it contains nothing but our mod.
    stray = profile / "chrome" / "zen-themes.json"
    if stray.exists():
        try:
            stray_data = json.loads(stray.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            stray_data = None
        if isinstance(stray_data, dict) and set(stray_data) <= {MOD_ID}:
            stray.unlink()
            print(f"removed stray {stray}")

    themes_file.parent.mkdir(parents=True, exist_ok=True)

    meta = json.loads((ROOT / "theme.json").read_text(encoding="utf-8"))
    mods[MOD_ID] = {
        "id": MOD_ID,
        "name": meta["name"],
        "description": meta["description"],
        "author": meta["author"],
        "version": meta["version"],
        "enabled": True,
        "preferences": True,
    }
    themes_file.write_text(
        json.dumps(mods, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    print(f"installed Frosted Zen into {mod_dir}")
    print(f"updated {themes_file}")
    print("Now fully restart Zen, then open Settings → Zen Mods → Frosted Zen.")


if __name__ == "__main__":
    main()
