import json
import unittest

from shapely import LineString

from cartons import geo_json_geometry, line_string_route
from support import BASE, ENGINES, GEOMETRY, OPTIONS, POINTS, RoutingCase


class FormatTests(RoutingCase):
    def test_geometry_and_costing_forwarding(self):
        for engine, profile in ENGINES:
            options = OPTIONS if engine == "valhalla" else None
            for function in (line_string_route, geo_json_geometry):
                with self.subTest(engine=engine, function=function.__name__):
                    result = function(BASE, POINTS, profile=profile, engine=engine,
                                      costing_options=options)
                    self.check_request(engine, profile, options=options)
                    if function is line_string_route:
                        self.assertIsInstance(result, LineString)
                        self.assertTrue(result.is_valid)
                        self.assertGreater(result.length, 0)
                        self.assertEqual([list(p) for p in result.coords], GEOMETRY)
                    else:
                        self.assertIsInstance(result, str)
                        self.assertEqual(json.loads(result), {
                            "type": "LineString", "coordinates": GEOMETRY,
                        })

    def test_invalid_coordinates(self):
        for function in (line_string_route, geo_json_geometry):
            with self.subTest(function=function.__name__), self.assertRaises(ValueError):
                function(BASE, [(7, 47)], "driving")
        self.send.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
