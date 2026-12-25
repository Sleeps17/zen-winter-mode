#!/usr/bin/env python3
"""Render preview/preview.html to the 600x400 marketplace screenshot image.png."""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML = ROOT / "preview" / "preview.html"
OUT = ROOT / "image.png"


def main() -> None:
    browsers = ["chromium", "chromium-browser", "google-chrome"]
    browser = next((shutil.which(name) for name in browsers if shutil.which(name)), None)
    if not browser:
        sys.exit("No Chromium/Chrome binary found to render the preview.")

    cmd = [
        browser,
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--hide-scrollbars",
        "--allow-file-access-from-files",
        "--force-device-scale-factor=1",
        f"--screenshot={OUT}",
        "--window-size=600,400",
        HTML.as_uri(),
    ]
    subprocess.run(cmd, check=True)
    print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
