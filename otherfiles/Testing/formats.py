import json
import unittest

import shapely
from shapely import LineString
from support import BASE, ENGINES, GEOMETRY, OPTIONS, POINTS, RoutingCase, response

import cartons
from cartons import geojson_geometry, linestring_route


class FormatTests(RoutingCase):
    def test_geometry_and_costing_forwarding(self):
        for engine, profile in ENGINES:
            options = OPTIONS if engine == "valhalla" else None
            for function in (linestring_route, geojson_geometry):
                with self.subTest(engine=engine, function=function.__name__):
                    result = function(BASE, POINTS, profile=profile, engine=engine,
                                      options={"costing_options": options})
                    self.check_request(engine, profile, options=options)
                    if function is linestring_route:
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
        for function in (linestring_route, geojson_geometry):
            with self.subTest(function=function.__name__), self.assertRaises(ValueError):
                function(BASE, [(7, 47)], "driving")
        self.send.assert_not_called()

    def test_export_round_trips(self):
        readers = {
            "wkt": shapely.from_wkt,
            "wkb": shapely.from_wkb,
            "hex_wkb": shapely.from_wkb,
            "geojson": shapely.from_geojson,
            "ragged_array": lambda data: shapely.from_ragged_array(*data)[0],
        }
        for engine, profile in ENGINES:
            key = "trips" if engine == "osrm" else "routes"
            geometry = {"type": "LineString", "coordinates": GEOMETRY}
            self.send.return_value = response({key: [{"geometry": geometry}]})
            for fmt, decode in readers.items():
                with self.subTest(engine=engine, fmt=fmt):
                    opts = {"trip": True}
                    data = cartons.route_export(BASE, POINTS, profile, engine, opts, fmt)
                    self.check_request(engine, profile, trip=True)
                    self.assertEqual(opts, {"trip": True})
                    self.assertTrue(decode(data).equals_exact(LineString(GEOMETRY), 1e-7))
                    if fmt == "wkb":
                        self.assertIsInstance(data, bytes)
                    if fmt == "hex_wkb":
                        self.assertIsInstance(data, str)

    def test_invalid_export(self):
        with self.assertRaises(ValueError):
            cartons.route_export(BASE, POINTS, "driving", format="bad")
        with self.assertRaises(ValueError):
            cartons.linestring_route(BASE, POINTS, "driving", options={"matrix": True})
        self.send.assert_not_called()


class GeometryTests(RoutingCase):
    def setUp(self):
        super().setUp()
        self.line = [(7, 47), (8, 47), (9, 47)]

    def tearDown(self):
        self.send.assert_not_called()

    def test_measurements(self):
        self.assertEqual(list(cartons.linestring(self.line).coords), self.line)
        self.assertEqual(cartons.length(self.line), 2)
        self.assertEqual(cartons.bounds(self.line), [7, 47, 9, 47])
        self.assertEqual(cartons.centroid(self.line), cartons.point((8, 47)))

    def test_transformations(self):
        self.assertEqual(list(cartons.reverse(self.line).coords), self.line[::-1])
        self.assertEqual(list(cartons.simplify(self.line, 0.01).coords), self.line[::2])
        pieces = cartons.split(self.line, self.line[1]).geoms
        self.assertEqual([list(part.coords) for part in pieces], [self.line[:2], self.line[1:]])
        self.assertGreater(cartons.buffer(self.line, 1).area, 4)
        self.assertAlmostEqual(cartons.buffer(self.line, 1, single_sided=True).area, 2)

    def test_comparisons(self):
        crossing = [(8, 46), (8, 48)]
        parallel = [(7, 48), (9, 48)]
        self.assertTrue(cartons.intersects([self.line, crossing]))
        self.assertEqual(cartons.distance([self.line, crossing]), 0)
        self.assertFalse(cartons.intersects([self.line, parallel]))
        self.assertEqual(cartons.distance([self.line, parallel]), 1)
        for operation in (cartons.intersects, cartons.distance):
            with self.subTest(operation=operation.__name__), self.assertWarns(UserWarning):
                self.assertEqual(operation([self.line, parallel, crossing]),
                                 operation([self.line, parallel]))

    def test_invalid_geometry(self):
        for operation in (cartons.intersects, cartons.distance):
            with self.subTest(operation=operation.__name__), self.assertRaises(ValueError):
                operation([self.line])
        with self.assertRaises(ValueError):
            cartons.simplify(self.line, 0)
        with self.assertRaises(ValueError):
            cartons.split(self.line, (7.5, 47))


if __name__ == "__main__":
    unittest.main(verbosity=2)
