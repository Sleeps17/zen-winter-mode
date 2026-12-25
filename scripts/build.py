#!/usr/bin/env python3
"""Build chrome.css from src/chrome.template.css and the SVG assets."""
from __future__ import annotations

import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PLACEHOLDERS = {
    "__SNOW_FINE_DATA_URI__": "snow-fine.svg",
    "__SNOW_SOFT_DATA_URI__": "snow-soft.svg",
    "__TREE_DATA_URI__": "tree.svg",
    "__DRIFTS_DATA_URI__": "drifts.svg",
    "__SLEIGH_DATA_URI__": "sleigh.svg",
    "__SANTA_RUN_DATA_URI__": "santa-run.svg",
}


def data_uri(svg: str) -> str:
    encoded = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    return f"data:image/svg+xml;base64,{encoded}"


def main() -> None:
    template = (ROOT / "src" / "chrome.template.css").read_text(encoding="utf-8")
    for placeholder, asset in PLACEHOLDERS.items():
        svg = (ROOT / "assets" / asset).read_text(encoding="utf-8")
        template = template.replace(placeholder, data_uri(svg))

    leftover = [p for p in PLACEHOLDERS if p in template]
    if leftover:
        raise SystemExit(f"Unresolved placeholders: {leftover}")

    (ROOT / "chrome.css").write_text(template, encoding="utf-8")
    print(f"built chrome.css ({len(template):,} bytes)")


if __name__ == "__main__":
    main()
