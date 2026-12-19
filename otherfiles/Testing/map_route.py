import unittest

from cartons import map_route
from support import BASE, ENGINES, GEOMETRY, POINTS, RoutingCase

TILES = "https://tiles.invalid/{z}/{x}/{y}.png"


class MapRouteTests(RoutingCase):
    def test_markers_follow_stops_and_line_follows_geometry(self):
        for engine, profile in ENGINES:
            for marker in (True, False):
                with self.subTest(engine=engine, marker=marker):
                    result = map_route(BASE, POINTS, osrm_profile=profile,
                                       color="purple", weight=7, tiles=TILES,
                                       attribution="Test tiles", engine=engine,
                                       marker=marker)
                    self.check_request(engine, profile)
                    self.check_map(result, GEOMETRY, "purple", 7, TILES,
                                   POINTS if marker else [])
                    self.assertIn("Test tiles", result.get_root().render())

    def test_invalid_latitude(self):
        with self.assertRaises(ValueError):
            map_route(BASE, [(7, 91), (8, 48)], "driving", "blue", 5, TILES, "Test")
        self.send.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
