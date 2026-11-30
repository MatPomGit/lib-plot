import sys
import unittest
from pathlib import Path
import xml.etree.ElementTree as ET
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from lib_plot import render_html, render_svg

def fixture():
    return {"schema_version": 1, "synthetic": True, "title": "Recovery",
            "x_label": "Time [s]", "y_label": "Output [0–1]",
            "traces": [{"name": "Static", "x": [0,1,2], "y": [0.2,0.8,0.6]},
                       {"name": "Adaptive", "x": [0,1,2], "y": [0.2,0.8,0.3]}]}

class PlotTests(unittest.TestCase):
    def test_svg(self):
        d = fixture()
        svg = render_svg(d)
        self.assertEqual(svg, render_svg(d))
        self.assertEqual(len(ET.fromstring(svg).findall("{http://www.w3.org/2000/svg}polyline")), 2)
        self.assertIn("Time [s]", svg)
    def test_html(self):
        d = fixture()
        s = render_html(d)
        self.assertEqual(s, render_html(d))
        for value in ("Synthetic demonstration", "type=\"range\"", "id=\"play\"", "id=\"reset\"", "id=\"payload\""):
            self.assertIn(value, s)
        self.assertNotIn("<script src=", s)
    def test_escape(self):
        d = fixture()
        d["title"] = d["traces"][0]["name"] = "</script><img src=x>"
        s = render_html(d)
        self.assertNotIn("<img src=x>", s)
        self.assertIn(r"\u003c/script\u003e", s)
    def test_invalid(self):
        for x,y in (([0,0],[1,2]), ([0,1],[1]), ([0,1],[1,float("nan")]), ([False,1],[1,2])):
            d = fixture()
            d["traces"][0].update(x=x,y=y)
            with self.assertRaises(ValueError):
                render_svg(d)
    def test_constant(self):
        d = fixture()
        for t in d["traces"]:
            t["y"] = [1,1,1]
        self.assertIn("<polyline", render_svg(d))

    def test_fixed_range(self):
        d = fixture()
        d["y_range"] = [0, 1]
        svg = render_svg(d)
        self.assertIn('0.25</text>', svg)
        self.assertIn('lib-plot:replace-y', render_html(d))
        for bounds in ([0.3,1], [1,0], [0,float("inf")], [False,1]):
            d["y_range"] = bounds
            with self.assertRaises(ValueError):
                render_svg(d)
