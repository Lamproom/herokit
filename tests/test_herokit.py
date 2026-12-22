import sys
import unittest

import herokit as kit
from herokit import bar, look, svgkit, ui, widgets


class HerokitTests(unittest.TestCase):
    def test_compat_sys_modules_registered(self):
        self.assertIs(sys.modules["bar"], bar)
        self.assertIs(sys.modules["svgkit"], svgkit)
        self.assertIs(sys.modules["widgets"], widgets)

    def test_palette_and_look_load(self):
        tokens, alpha = look.palette()
        self.assertIn("panel", tokens)
        self.assertIn("frost", tokens)
        self.assertIn("burn", tokens)
        self.assertGreater(alpha, 0.0)
        lk = kit.Look()
        style = lk.style("window.drawer", "box.panel")
        self.assertTrue(style.background.hex.startswith("#"))

    def test_bar_layout_and_widgets(self):
        self.assertGreater(len(bar.ALL), 0)
        self.assertIn("custom/roundhouse", widgets.WIDGETS)
        defaults = bar.defaults()
        self.assertIn("custom/roundhouse", defaults)
        tl = kit.timeline({"custom/waybill": [(1.0, "needs"), (2.0, "calm")]}, loop=4.0, still=1.5)
        self.assertEqual(tl.state_at("custom/waybill", 1.5), "needs")

    def test_svg_and_widget_layout(self):
        svg = svgkit.Svg(4.0)
        svg.add('<rect width="320" height="120" fill="#15171a"/>')
        text = svg.render(320, 120, "test")
        self.assertIn("<svg", text)
        self.assertIn("</svg>", text)
        lk = kit.Look()
        box = ui.VBox([ui.Label("Hello"), ui.chip("ok", status="go")])
        self.assertIsNotNone(box)
        self.assertTrue(lk.defines["ba_frost"].startswith("#"))


if __name__ == "__main__":
    unittest.main()
