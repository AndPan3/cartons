import json
import unittest
from urllib.parse import parse_qs, urlsplit

import requests

from support import BASE, ENGINES, POINTS, RoutingCase, response

from cartons import snap


class SnapTests(RoutingCase):
    def test_osrm_single_and_multiple_coordinates(self):
        for points in (POINTS[:1], POINTS):
            with self.subTest(points=points):
                data = [{"code": "Ok", "waypoints": [
                    {"location": [lon, lat], "distance": 12.5, "name": "Road"}
                ]} for lon, lat in points]
                self.send.side_effect = [response(item) for item in data]
                self.assertEqual(snap(BASE + "/", points, "driving", " OSRM "), data)
                self.assertEqual(self.send.call_count, len(points))
                for call, (lon, lat) in zip(self.send.call_args_list, points):
                    request = call.args[0]
                    url = urlsplit(request.url)
                    self.assertEqual(request.method, "GET")
                    self.assertEqual(url.netloc, "routing.invalid")
                    self.assertEqual(url.path, f"/nearest/v1/driving/{lon},{lat}")
                    self.assertEqual(parse_qs(url.query), {"number": ["1"]})
                    self.assertEqual(call.kwargs["timeout"], 30)
                self.send.reset_mock()

    def test_valhalla_single_and_multiple_coordinates(self):
        for points in (POINTS[:1], POINTS):
            with self.subTest(points=points):
                data = [
                    {"input_lon": lon, "input_lat": lat,
                     "edges": [{"correlated_lon": lon, "correlated_lat": lat, "distance": 12.5}]}
                    for lon, lat in points
                ]
                self.send.return_value = response(data)
                self.assertEqual(snap(BASE, points, "auto"), data)
                self.send.assert_called_once()
                request = self.send.call_args.args[0]
                self.assertEqual((request.method, request.url), ("POST", BASE + "/locate"))
                self.assertEqual(json.loads(request.body), {
                    "locations": [{"lon": lon, "lat": lat} for lon, lat in points],
                    "costing": "auto", "verbose": True,
                })
                self.assertEqual(self.send.call_args.kwargs["timeout"], 30)
                self.send.reset_mock()

    def test_invalid_coordinates_never_sent(self):
        for engine, profile in ENGINES:
            for points in ([], [(181, 47)], [(7, 91), (8, 48)], [(True, 47)], [(7,)]):
                with self.subTest(engine=engine, points=points), self.assertRaises(ValueError):
                    snap(BASE, points, profile, engine)
        self.send.assert_not_called()

    def test_unsupported_engine_never_sent(self):
        for engine in ("unsupported", " Google Maps ", ""):
            with self.subTest(engine=engine), self.assertRaisesRegex(ValueError, "Unsupported engine"):
                snap(BASE, POINTS[:1], "driving", engine)
        self.send.assert_not_called()

    def test_http_errors(self):
        for engine, profile in ENGINES:
            with self.subTest(engine=engine):
                self.send.return_value = response({}, 503)
                with self.assertRaises(requests.HTTPError):
                    snap(BASE, POINTS[:1], profile, engine)

    def test_transport_errors(self):
        for engine, profile in ENGINES:
            for error in (requests.Timeout, requests.ConnectionError):
                self.send.side_effect = error
                with self.subTest(engine=engine, error=error), self.assertRaises(error):
                    snap(BASE, POINTS[:1], profile, engine)


if __name__ == "__main__":
    unittest.main(verbosity=2)
