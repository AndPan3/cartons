import unittest

import cartons


class PublicAPI(unittest.TestCase):
    def test_package_exports(self):
        names = (
            "route", "geocode_route", "geocode", "reverse_geocode", "request",
            "isochrones", "geocode_isochrones", "snap", "map_route", "draw", "quick_map",
            "map_geocode", "map_geocode_route", "map_isochrones",
            "map_geocode_isochrones", "merge", "markers", "linestring_route", "geojson_geometry",
            "route_export", "point", "linestring", "simplify", "bounds",
            "centroid", "buffer", "intersects", "distance", "length", "reverse", "split",
        )
        for name in names:
            with self.subTest(name=name):
                self.assertTrue(callable(getattr(cartons, name)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
