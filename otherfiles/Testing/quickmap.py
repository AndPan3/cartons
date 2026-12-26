import unittest

from support import BASE, ENGINES, GEOMETRY, POINTS, TILES, RoutingCase

from cartons import quick_map


class QuickMapTests(RoutingCase):
    def test_both_engines(self):
        for engine, profile in ENGINES:
            with self.subTest(engine=engine):
                kwargs = {} if engine == "osrm" else {"engine": engine}
                result = quick_map(BASE, POINTS, profile, **kwargs)
                self.check_request(engine, profile)
                self.check_map(result, GEOMETRY, "red", 5, TILES)

    def test_tooltip(self):
        for engine, profile in ENGINES:
            with self.subTest(engine=engine):
                result = quick_map(BASE, POINTS, profile, engine=engine,
                                   tooltip="Named route")
                self.check_request(engine, profile)
                self.assertIn("Named route", result.get_root().render())
                result = quick_map(BASE, POINTS, profile, engine=engine)
                self.check_request(engine, profile)
                self.assertNotIn(".bindTooltip(", result.get_root().render())

    def test_invalid_longitude(self):
        with self.assertRaises(ValueError):
            quick_map(BASE, [(181, 47), (8, 48)], "driving")
        self.send.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
