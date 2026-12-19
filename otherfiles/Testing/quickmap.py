import unittest

from cartons import quick_map
from support import BASE, ENGINES, GEOMETRY, POINTS, RoutingCase


class QuickMapTests(RoutingCase):
    def test_both_engines(self):
        for engine, profile in ENGINES:
            with self.subTest(engine=engine):
                kwargs = {} if engine == "osrm" else {"engine": engine}
                result = quick_map(BASE, POINTS, profile, **kwargs)
                self.check_request(engine, profile)
                self.check_map(result, GEOMETRY, "red", 5, "tile.mierune.co.jp")

    def test_invalid_longitude(self):
        with self.assertRaises(ValueError):
            quick_map(BASE, [(181, 47), (8, 48)], "driving")
        self.send.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
