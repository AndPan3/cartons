import unittest
from itertools import product

import requests

from cartons import route
from support import BASE, ENGINES, GEOMETRY, OPTIONS, POINTS, RoutingCase, response


class RouteTests(RoutingCase):
    def test_default_engine_and_two_stops(self):
        self.send.return_value = response({"routes": [{"geometry": "encoded"}]})
        data = route(BASE, [(-1.2, 45), (0, 47)], " Custom ")
        self.assertEqual(data["routes"][0]["geometry"], "encoded")
        self.send.assert_called_once()
        self.assertEqual(self.send.call_args.args[0].url,
                         BASE + "/route/v1/custom/-1.2,45;0,47?overview=full")

    def test_osrm_services_and_geometry(self):
        for trip, geojson in product((False, True), repeat=2):
            with self.subTest(trip=trip, geojson=geojson):
                geometry = {"type": "LineString", "coordinates": GEOMETRY}
                data = {"code": "Ok", "trips" if trip else "routes": [
                    {"geometry": geometry if geojson else "encoded"}]}
                self.send.return_value = response(data)
                result = route(BASE, POINTS, " Driving ", engine=" OSRM ",
                               geojson=geojson, trip=trip)
                self.check_request("osrm", "driving", trip=trip, geojson=geojson)
                self.assertEqual(result, data)

    def test_valhalla_services_geometry_and_costing(self):
        for trip, geojson, options in product((False, True), (False, True), (None, OPTIONS)):
            with self.subTest(trip=trip, geojson=geojson, options=options):
                data = ({"routes": [{"geometry": {"type": "LineString",
                                                  "coordinates": GEOMETRY}}]}
                        if geojson else {"trip": {"legs": [{"shape": "encoded"}]}})
                self.send.return_value = response(data)
                result = route(BASE, POINTS, " AUTO ", " Valhalla ", geojson,
                               options, trip=trip)
                self.check_request("valhalla", "auto", trip=trip,
                                   geojson=geojson, options=options)
                self.assertEqual(result, data)

    def test_invalid_input_never_sent(self):
        with self.assertRaisesRegex(ValueError, "djibouti"):
            route(BASE, POINTS, "driving", engine="djibouti")
        for engine, profile in ENGINES:
            for points in ([], [(7, 47)], [(8, 91), (7, 47)], [(False, 47), (7, 47)]):
                with self.subTest(engine=engine, points=points), self.assertRaises(ValueError):
                    route(BASE, points, profile, engine=engine)
        self.send.assert_not_called()

    def test_http_errors_propagate_before_decoding(self):
        for engine, profile in ENGINES:
            for status in (400, 503):
                with self.subTest(engine=engine, status=status):
                    self.send.return_value = response({}, status)
                    self.send.return_value._content = b"not JSON"
                    with self.assertRaises(requests.HTTPError) as caught:
                        route(BASE, POINTS, profile, engine=engine)
                    self.assertEqual(caught.exception.response.status_code, status)

    def test_transport_errors(self):
        for engine, profile in ENGINES:
            for error in (requests.Timeout, requests.ConnectionError):
                self.send.side_effect = error
                with self.subTest(engine=engine, error=error), self.assertRaises(error):
                    route(BASE, POINTS, profile, engine=engine)


if __name__ == "__main__":
    unittest.main(verbosity=2)
