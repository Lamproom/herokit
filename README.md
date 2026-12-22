<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Lamproom/brand/main/headers/herokit-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Lamproom/brand/main/headers/herokit-light.png">
    <img alt="Herokit" src="https://raw.githubusercontent.com/Lamproom/brand/main/headers/herokit-dark.png" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/Lamproom/herokit/actions/workflows/ci.yml"><img src="https://github.com/Lamproom/herokit/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/Lamproom/herokit/releases/latest"><img src="https://img.shields.io/github/v/release/Lamproom/herokit?color=88c0d0&label=release" alt="Release"></a>
  <img src="https://img.shields.io/badge/status-pre--1.0-ebcb8b" alt="Pre-1.0">
  <img src="https://img.shields.io/badge/python-%3E%3D3.11-a3be8c" alt="Python >=3.11">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-b48ead" alt="MIT license"></a>
</p>

Shared bar and drawer SVG animation toolkit used by every [Lamproom](https://github.com/Lamproom) README hero and the suite tour in `dot-files`.

## Modules

- `herokit.look`: reads `bar-anchor`'s `src/palette.rs` and `src/look.css` (with bundled fallbacks in `herokit/defaults/`).
- `herokit.bar` and `herokit.widgets`: renders Gantry's bar pills, micro-instruments, and widget states.
- `herokit.ui`: GTK-style SVG layout primitives matching `bar-anchor`'s `widgets.rs`.
- `herokit.scene`: canonical desktop canvas, camera zooms, cursor paths, and drawer motion.
- `herokit.svgkit`: keyframe SVG builder and Nerd Font subsetting via `fonttools`.

## Usage

Install editable or add a sibling checkout to `sys.path`:

```sh
pip install -e ~/Sites/herokit
```

Each app's `docs/assets/hero.py` checks `HEROKIT` / sibling `~/Sites/herokit` first and falls back to `DOT_FILES/docs/bar`.

Environment overrides:

- `BAR_APPS`: directory holding sibling checkouts (`bar-anchor`, `gantry`, `dot-files`).
- `HEROKIT_GANTRY_TOML`: path to a custom `gantry.toml`.
- `BAR_FONT` / `BAR_FONT_BOLD`: override the embedded JetBrains Mono Nerd Font path.

## Test

```sh
python3 -m py_compile herokit/*.py tests/*.py
python3 -m unittest discover -s tests -v
```

## License

[MIT](LICENSE)
