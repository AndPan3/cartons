import unittest

import cartons


class PublicAPI(unittest.TestCase):
    def test_package_exports(self):
        for name in ("route", "draw", "quick_map", "map_route",
                     "line_string_route", "geo_json_geometry"):
            with self.subTest(name=name):
                self.assertTrue(callable(getattr(cartons, name)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
