# Frosted Zen

A cozy winter theme (mod) for [Zen Browser](https://zen-browser.app): frosted
glass surfaces, a slow aurora glow, soft snowfall, snowball tabs, a decorated
tree and two little holiday animations.

Pure CSS — no JavaScript, no network requests, no remote assets. All artwork
is embedded in `chrome.css` as inline SVG data URIs, so the mod works offline
and needs no permissions beyond Zen's regular userstyle mods.

![Frosted Zen preview](image.png)

## Features

- **Polar Night / Polar Day** — light and dark palette driven by Zen's colour
  scheme (`light-dark()`), with a winter gradient backdrop.
- **Frosted glass** — translucent sidebar, URL bar and tab surfaces with icy
  borders, top highlights and optional backdrop blur.
- **Snowball tabs** — rounded frosted tabs; the active tab gets an accent glow
  and new tabs drop in with a gentle bounce.
- **Snowfall** — two tiled layers of fine white flakes drift over the window,
  while snowbanks slowly grow along the bottom edge (90 s in Calm, 45 s in
  Snowfall). Hover the workspace indicator to clear the banks; they grow again
  after the pointer leaves. Set Snowfall to `Off` to hide the snow layer.
- **Christmas tree** — a spruce with lights and wrapped gifts on the sidebar
  side of the window, above the bottom controls.
- **Aurora drift** — a very slow, compositor-friendly backdrop drift.
- **Walking Santa** — once a minute Santa walks across the bottom of the window
  for 30 seconds, waving halfway, then rests offscreen for 30 seconds.
- **Sleigh fly-by** — in Festive mode, Santa in his sleigh with a galloping
  reindeer (and a glowing red nose) flies across the top every ~90 seconds.
- **Accent-aware** — changing the accent recolours the backdrop, sidebar, URL
  bar, active tab, glow, snow tint and control highlights live.
- **Accessibility & performance** — decorative motion is disabled with
  `prefers-reduced-motion: reduce`, paused when the window is inactive, and the
  main motion uses compositor-friendly `transform`/`opacity`. Backdrop blur is
  disabled with `prefers-reduced-transparency: reduce` or by turning the glass
  preference off (surfaces fall back to solid backgrounds).

## Preferences

The mod exposes four settings in **Settings → Zen Mods → Frosted Zen**:

| Preference | Values | Default | Description |
| --- | --- | --- | --- |
| **Snowfall** | `Off`, `Calm`, `Snowfall` | `Calm` | Hides the snow layer, or changes its opacity, fall speed and snowbank growth speed. |
| **Holiday animations** | `Off`, `Calm`, `Festive` | `Calm` | `Calm` keeps ambient motion and the walking Santa; `Festive` adds the sleigh fly-by every ~90 s; `Off` disables all decorative motion. |
| **Accent colour** | `Ice`, `Aurora`, `Cranberry` | `Ice` | Cool sky blue, teal-green northern lights, or warm cranberry red. |
| **Frosted glass blur** | on / off | on | Switches between translucent blurred surfaces and solid backgrounds. |

## Requirements

- Zen Browser 1.28 or newer (uses Zen 1.28's profile-root `zen-themes.json`
  and the `-moz-pref` media query).
- Tested on Zen 1.28b.

## Install locally

> The **Import Mods** button in Settings → Zen Mods is for `zen-mods-export.json`
> files exported from the store: it re-downloads mods by ID from the official
> registry and cannot install a local CSS folder. Use one of the options below.

### Option A — helper script (recommended)

Find your profile folder via `about:support` → **Open Profile Folder**, then run
from the repository root:

```sh
python3 scripts/install_local.py --profile "/path/to/your/zen/profile"
```

The script copies the mod into `<profile>/chrome/zen-themes/frosted-zen/` and
safely merges the entry into `<profile>/zen-themes.json` (Zen 1.28+ keeps the
mods database in the profile root; a `.json.bak` backup is created). Fully
restart Zen afterwards.

### Option B — manual copy

1. Copy this folder to your Zen profile:
   `<profile>/chrome/zen-themes/frosted-zen/`
2. Register it in `<profile>/zen-themes.json` (profile root, not under `chrome/`):

```json
{
  "frosted-zen": {
    "id": "frosted-zen",
    "name": "Frosted Zen",
    "description": "A cozy winter theme: frosted glass, aurora glow, snowfall, and a flying sleigh.",
    "author": "Sleeps17",
    "version": "1.0.0",
    "enabled": true,
    "preferences": true
  }
}
```

3. Fully restart Zen, then open **Settings → Zen Mods → Frosted Zen**.

### Troubleshooting

- Changes to `chrome.css` need a **full restart** of Zen; toggling preferences
  inside the mod settings applies on the fly.
- If the mod is missing in Settings → Zen Mods, make sure the entry was added
  to `<profile>/zen-themes.json` in the profile root (not inside `chrome/`) and
  that `chrome/zen-themes/frosted-zen/chrome.css` exists.
- If there is no blur, check that **Frosted glass blur** is enabled and that
  the system does not request reduced transparency.

## Project layout

```
chrome.css                  built single-file mod (installed/submitted as-is)
preferences.json            Zen Mods settings schema
theme.json                  theme metadata
image.png                   600×400 marketplace preview screenshot
README.md                   this file
LICENSE                     MIT license
src/chrome.template.css     readable source with asset placeholders
assets/                     SVG sources: snow tiles, snowbanks, tree, snowflake,
                            sleigh and Santa sprite sheets
scripts/gen_assets.py       regenerates the SVG assets
scripts/build.py            embeds the SVG assets into chrome.css
scripts/build_preview.py    renders image.png from preview/preview.html
scripts/install_local.py    safely installs the mod into a Zen profile
preview/preview.html        mock-up of the Zen UI used for the screenshot
```

## Development

Edit `src/chrome.template.css` or the SVG generators, then rebuild:

```sh
python3 scripts/gen_assets.py   # regenerate assets/*.svg
python3 scripts/build.py        # build chrome.css
python3 scripts/build_preview.py  # rebuild image.png (requires Chromium/Chrome)
```

Commit both the sources and the generated `chrome.css` / `image.png`: Zen
installs `chrome.css` directly and the registry expects the 600×400 PNG.

## Publishing to Zen Mods Registry

- Name: `Frosted Zen` (11 characters, unique in the registry).
- Description: 80 characters (limit is 100).
- Screenshot: `image.png`, 600×400 PNG.
- Preferences: `preferences.json` (valid JSON list; dropdown values contain no
  spaces or special characters).
- All aesthetic assets are inline SVG data URIs; there are no external requests.
- `chrome.css` does not use `@-moz-document url-prefix("chrome://")`.

Submit a new theme issue in
[zen-browser/theme-store](https://github.com/zen-browser/theme-store/issues/new/choose)
with the name, description, homepage, screenshot URL, CSS, README and
preferences from this repository.

## License

[MIT](LICENSE) © 2026 Sleeps17
