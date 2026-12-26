import unittest

import folium

from support import POINTS, TILES, RoutingCase

from cartons import markers


class MarkerTests(RoutingCase):
    def test_labelled_markers(self):
        points = POINTS[:2]
        names = ["Zürich", "Basel"]
        result = markers(points, names)
        self.assertIsInstance(result, folium.Map)
        layers = list(result._children.values())
        items = [layer for layer in layers if isinstance(layer, folium.Marker)]
        self.assertEqual([item.location for item in items], [[lat, lon] for lon, lat in points])
        self.assertEqual(
            [next(t.text for t in item._children.values() if isinstance(t, folium.Tooltip))
             for item in items], names,
        )
        bounds, = [layer for layer in layers if isinstance(layer, folium.FitBounds)]
        self.assertEqual(bounds.bounds, [[lat, lon] for lon, lat in points])
        self.assertEqual(bounds.options["maxZoom"], 16)
        html = result.get_root().render()
        for token in (TILES, "Zürich", "Basel", "L.marker"):
            self.assertIn(token, html)
        self.send.assert_not_called()

    def test_single_and_unlabelled_markers(self):
        for points, names in [(POINTS[:1], ["Zürich"]), (POINTS, [])]:
            with self.subTest(points=points, names=names):
                result = markers(points, names, tiles="OpenStreetMap",
                                 attr="© OpenStreetMap contributors")
                html = result.get_root().render()
                self.assertEqual(sum(isinstance(x, folium.Marker) for x in result._children.values()),
                                 len(points))
                self.assertIn("tile.openstreetmap.org", html)
                if not names:
                    self.assertNotIn(".bindTooltip(", html)
                else:
                    self.assertIn(names[0], html)
        self.send.assert_not_called()

    def test_tooltip_count(self):
        for names in (["One"], ["One", "Two", "Three"]):
            with self.subTest(names=names), self.assertRaises(ValueError):
                markers(POINTS[:2], names)
        self.send.assert_not_called()

    def test_invalid_coordinates(self):
        for points in ([], [(181, 47)], [(7, 91), (8, 48)], [(True, 47)], [(7,)]):
            with self.subTest(points=points), self.assertRaises(ValueError):
                markers(points, [])
        self.send.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
