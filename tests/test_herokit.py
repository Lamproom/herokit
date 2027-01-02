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

    def test_em_sizes_follow_the_parent(self):
        lk = kit.Look(app_css="box.a { font-size: 20px; } .b { font-size: 0.5em; } .c { font-size: 2rem; }")
        self.assertEqual(lk.style("window.drawer", "box.a", "label.b").font_size, 10.0)
        self.assertEqual(lk.style("window.drawer", "box.a", "box.b", "label").font_size, 10.0)
        self.assertEqual(lk.style("window.drawer", "box.a", "label.c").font_size, 26.0)

    def test_em_padding_is_of_the_elements_own_size(self):
        lk = kit.Look(app_css=".b { font-size: 10px; padding: 0.2em 0.5em 3px 1px; }")
        self.assertEqual(lk.style("window.drawer", "label.b").padding, [2.0, 5.0, 3.0, 1.0])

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

    def test_coupler_drives_lamp(self):
        states = widgets.WIDGETS["custom/coupler-drives"].states
        self.assertEqual(bar.tone_for("coupler-drives", states["empty"]), "dim")
        self.assertEqual(bar.tone_for("coupler-drives", states["mounted"]), "frost")
        self.assertEqual(bar.tone_for("coupler-drives", states["flushing"]), "yellow")
        self.assertEqual(bar.tone_for("coupler-drives", states["locked"]), "yellow")
        self.assertEqual(bar.tone_for("coupler-drives", states["blocked"]), "red")

        self.assertEqual(bar.display_spec("coupler-drives", states["mounted"])[0], "")
        self.assertEqual(bar.display_spec("coupler-drives", states["flushing"])[0], "38.4 MB/s")
        self.assertEqual(bar.display_spec("coupler-drives", states["locked"])[0], "1")
        self.assertEqual(bar.display_spec("coupler-drives", states["blocked"])[0], "1")

        self.assertEqual(bar.instrument_width("coupler-drives", states["mounted"]), 22.0)
        self.assertTrue(bar.is_pulsing("coupler-drives", states["flushing"]))
        self.assertTrue(bar.is_pulsing("coupler-drives", states["blocked"]))
        self.assertFalse(bar.is_pulsing("coupler-drives", states["mounted"]))
        self.assertFalse(bar.is_pulsing("coupler-drives", states["locked"]))

        svg = svgkit.Svg(4.0)
        bar.draw_instrument(svg, "coupler-drives", states["mounted"], 10.0, 0.0, 22.0, 30.0, 10.0, 0.0)
        rendered = svg.render(40, 40, "drives")
        self.assertIn('<circle cx="16.00"', rendered)
        self.assertIn('r="2.0"', rendered)

    def test_freight_lamp(self):
        states = widgets.WIDGETS["custom/freight"].states
        self.assertEqual(bar.tone_for("freight", states["idle"]), "dim")
        self.assertEqual(bar.tone_for("freight", states["transfer"]), "frost")
        self.assertEqual(bar.tone_for("freight", states["conflict"]), "red")
        self.assertEqual(bar.tone_for("freight", states["failed"]), "red")
        self.assertEqual(bar.display_spec("freight", states["idle"])[0], "")
        self.assertEqual(bar.display_spec("freight", states["transfer"])[0], "64%")
        self.assertEqual(bar.display_spec("freight", states["conflict"])[0], "!")
        self.assertEqual(bar.instrument_width("freight", states["idle"]), 22.0)
        self.assertFalse(bar.is_pulsing("freight", states["idle"]))
        self.assertTrue(bar.is_pulsing("freight", states["transfer"]))
        self.assertTrue(bar.is_pulsing("freight", states["conflict"]))
        svg = svgkit.Svg(4.0)
        bar.draw_instrument(svg, "freight", states["transfer"], 10.0, 0.0, 22.0, 30.0, 10.0, 0.0)
        rendered = svg.render(40, 40, "freight")
        self.assertIn('rx="1.80"', rendered)
        self.assertGreater(bar.ALL["custom/freight"].width_for("idle"), 0.0)
        self.assertEqual(bar.ALL["custom/coupler-drives"].width_for("empty"), 0.0)
        tl = kit.timeline({"group/desk-drawer": [(0.0, "closed"), (1.0, "open"), (3.0, "closed")]}, loop=4.0, still=2.0)
        self.assertEqual(tl.layout(0.5)[0]["custom/freight"][1], 0.0)
        self.assertGreater(tl.layout(1.5)[0]["custom/freight"][1], 0.0)

    def test_tablet_network_lamp_states(self):
        states = widgets.WIDGETS["custom/tablet"].states
        self.assertEqual(bar.tone_for("tablet", states["lan-ok"]), "green")
        self.assertEqual(bar.tone_for("tablet", states["wifi-ok"]), "green")
        self.assertEqual(bar.tone_for("tablet", states["portal"]), "orange")
        self.assertEqual(bar.tone_for("tablet", states["down"]), "red")


if __name__ == "__main__":
    unittest.main()
