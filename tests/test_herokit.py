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

    def test_display_spec_respects_show_value(self):
        desk = widgets.WIDGETS["custom/points"].states["speakers"]
        headset = widgets.WIDGETS["custom/points"].states["headset"]
        muted = widgets.WIDGETS["custom/points"].states["muted"]
        self.assertEqual(bar.display_spec("points", desk, show_value=False)[0], "\U000f04c3 Desk")
        self.assertEqual(bar.display_spec("points", desk, show_value=True)[0], "\U000f04c3 Desk 42%")
        self.assertEqual(bar.display_spec("points", headset, show_value=False)[0], "\U000f02ce Nova")
        self.assertEqual(bar.display_spec("points", headset, show_value=True)[0], "\U000f02ce Nova 42%")
        self.assertEqual(bar.display_spec("points", muted, show_value=False)[0], "\U000f075f Desk muted")
        legacy_desk = widgets.State("\U000f04c3 Desk 42", "quiet", vol=0.42)
        self.assertEqual(bar.display_spec("points", legacy_desk, show_value=False)[0], "\U000f04c3 Desk")
        self.assertEqual(bar.display_spec("points", legacy_desk, show_value=True)[0], "\U000f04c3 Desk 42%")

        coupler = widgets.WIDGETS["custom/coupler"].states["ok"]
        self.assertEqual(bar.display_spec("coupler", coupler, show_value=False)[0], "")
        self.assertEqual(bar.display_spec("coupler", coupler, show_value=True)[0], "85%")

        broker = widgets.WIDGETS["custom/broker"].states["live"]
        self.assertEqual(bar.display_spec("broker", broker, show_value=False)[0], "")
        self.assertEqual(bar.display_spec("broker", broker, show_value=True)[0], "6")

        waybill = widgets.WIDGETS["custom/waybill"].states["needs"]
        self.assertEqual(bar.display_spec("waybill", waybill, show_value=False)[0], "\u25cf")
        self.assertEqual(bar.display_spec("waybill", waybill, show_value=True)[0], "\u25cf 1")

        telegraph = widgets.WIDGETS["custom/telegraph"].states["red"]
        self.assertEqual(bar.display_spec("telegraph", telegraph, show_value=False)[0], "\U000f009a")
        self.assertEqual(bar.display_spec("telegraph", telegraph, show_value=True)[0], "\U000f009a 3")

        shot = widgets.WIDGETS["custom/lineside"].states["fresh"]
        ask = widgets.WIDGETS["custom/lineside"].states["amber"]
        self.assertEqual(bar.display_spec("lineside", shot, show_value=False)[0], "\U000f0100")
        self.assertEqual(bar.display_spec("lineside", shot, show_value=True)[0], "\U000f0100 1")
        self.assertEqual(bar.display_spec("lineside", ask, show_value=False)[0], "\U000f0100")
        self.assertEqual(bar.display_spec("lineside", ask, show_value=True)[0], "\U000f0100 1?")

        # Non-badge text stays untouched when show_value is False.
        held = widgets.WIDGETS["custom/layover"].states["held"]
        self.assertEqual(bar.display_spec("layover", held, show_value=False)[0], "\U000f0594 1h")
        stale = widgets.WIDGETS["custom/tablet"].states["stale"]
        self.assertEqual(bar.display_spec("tablet", stale, show_value=False)[0], "\U000f0319 stale")
        tannoy = widgets.State("Artist - Track 2", "playing")
        self.assertEqual(bar.display_spec("tannoy", tannoy, show_value=False)[0], "Artist - Track 2")
        timetable = widgets.WIDGETS["custom/timetable"].states["upcoming"]
        self.assertEqual(
            bar.display_spec("timetable", timetable, show_value=False)[0],
            "\U000f00ed Standup in 28m",
        )


if __name__ == "__main__":
    unittest.main()
