import tempfile
import unittest
from pathlib import Path

import folium

from support import ATTRIBUTION, BASE, CONTOURS, GEOMETRY, POINTS, TILES, RoutingCase, response

import cartons


class MergeTests(RoutingCase):
    def test_route_isochrone_and_markers(self):
        route = cartons.quick_map(BASE, POINTS, "driving", tooltip="Named route")
        self.send.assert_called_once()
        self.send.reset_mock()
        self.send.return_value = response(CONTOURS)
        iso = cartons.map_isochrones(BASE, POINTS[0], "auto", [5, 10], TILES, ATTRIBUTION)
        self.send.assert_called_once()
        self.send.reset_mock()
        markers = cartons.markers(POINTS[:2], ["Zürich", "Basel"])
        folium.LayerControl().add_to(markers)

        originals = [route, iso, markers]
        original_children = [list(m._children.values()) for m in originals]
        original_bounds = [m.get_bounds() for m in originals]
        result = cartons.merge(originals, tiles="OpenStreetMap", attr="© OpenStreetMap contributors")
        self.assertIsInstance(result, folium.Map)
        layers = list(result._children.values())
        for kind, count in ((folium.TileLayer, 1), (folium.FitBounds, 1),
                            (folium.PolyLine, 1), (folium.GeoJson, 1),
                            (folium.Marker, 3), (folium.LayerControl, 0)):
            with self.subTest(kind=kind):
                self.assertEqual(sum(isinstance(x, kind) for x in layers), count)
        line, = [x for x in layers if isinstance(x, folium.PolyLine)]
        self.assertEqual(line.locations, [[lat, lon] for lon, lat in GEOMETRY])
        expected = [
            [min(b[0][i] for b in original_bounds) for i in (0, 1)],
            [max(b[1][i] for b in original_bounds) for i in (0, 1)],
        ]
        self.assertEqual(result.get_bounds(), expected)
        fit, = [x for x in layers if isinstance(x, folium.FitBounds)]
        self.assertEqual(fit.bounds, expected)
        for original, children in zip(originals, original_children):
            self.assertEqual(list(original._children.values()), children)
            for child in children:
                self.assertIs(child._parent, original)
                self.assertFalse(any(child is merged for merged in layers))
            self.assertIn("L.map", original.get_root().render())

        html = result.get_root().render()
        for token in ("Named route", "Zürich", "Basel", "Minutes", "L.polyline",
                      "L.geoJson", "L.marker", "tile.openstreetmap.org"):
            self.assertIn(token, html)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "combined.html"
            result.save(str(path))
            self.assertIn("Named route", path.read_text(encoding="utf-8"))
        self.send.assert_not_called()

    def test_default_tiles_and_single_map(self):
        m = cartons.draw(POINTS)
        result = cartons.merge([m])
        self.assertEqual(result.get_bounds(), m.get_bounds())
        self.assertIn(TILES, result.get_root().render())
        self.send.assert_not_called()

    def test_empty_maps(self):
        for maps in ([], [folium.Map()], [folium.Map(), folium.Map()]):
            with self.subTest(maps=maps), self.assertRaises(ValueError):
                cartons.merge(maps)
        self.send.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
