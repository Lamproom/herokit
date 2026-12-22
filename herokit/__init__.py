"""herokit: the bar and the drawer chrome every Lamproom app hero draws with.

An app's README hero (`docs/assets/hero.py`) imports it from the dot-files
checkout beside the app:

    import os, sys
    sys.dont_write_bytecode = True  # leave no __pycache__ in dot-files
    if "herokit" not in sys.modules:  # dot-files' build.py has it loaded already
        sys.path.insert(0, os.path.join(os.environ.get("DOT_FILES", os.path.expanduser("~/Sites/dot-files")), "docs/bar"))
    import herokit as kit

and gets:

- `kit.Look`: bar-anchor's look (palette.rs and look.css, read at build
  time) with the app's own stylesheet on top.
- The drawer widgets (`kit.Panel`, `kit.header`, `kit.tabs`, `kit.Label`,
  `kit.Button`, `kit.chip`, `kit.footer`, `kit.Spark`, `kit.Meter`, ...),
  laid out the way GTK lays out a drawer, in the embedded font.
- `kit.Hero`: the canonical desk with the real bar (docs/bar/bar.py, the
  same code build.py draws the suite's hero with), a camera onto it, window
  chrome, the cursor and its clicks, and drawers that open as bar-anchor's
  motion opens them.

docs/bar/README.md has the whole story: the canonical desk, the state
overrides, the camera and how to check a hero against the real drawer.
"""

import sys

sys.dont_write_bytecode = True  # no __pycache__ beside the kit

from . import bar, look, scene, svgkit, ui, widgets  # noqa: E402
from .look import Color, Look, palette  # noqa: E402
from .scene import (  # noqa: E402
    CANVAS_H, CANVAS_W, GAP, MIN_ZOOM, Hero, Placed, View, frame, modules, place, spring, timeline, wallpaper,
    window,
)
from .ui import (  # noqa: E402
    Box, Button, Drawn, HBox, Label, Meter, Panel, Space, Spark, VBox, actions, badge, chip, footer, header, hint,
    key_badge, lamp, menu, notice, row, section, strip, tabs, tile, well,
)

# Keep existing app hero.py imports (`from svgkit import ...`, `import bar`) working seamlessly.
sys.modules.setdefault("bar", bar)
sys.modules.setdefault("svgkit", svgkit)
sys.modules.setdefault("widgets", widgets)

__all__ = [
    "Box", "Button", "CANVAS_H", "CANVAS_W", "Color", "Drawn", "GAP", "HBox", "Hero", "Label", "Look", "MIN_ZOOM",
    "Meter", "Panel", "Placed", "Space", "Spark", "VBox", "View", "actions", "badge", "bar", "chip", "footer",
    "frame", "header", "hint", "key_badge", "lamp", "look", "menu", "modules", "notice", "palette", "place",
    "row", "scene", "section", "spring", "strip", "svgkit", "tabs", "tile", "timeline", "ui", "wallpaper", "well",
    "widgets", "window",
]
