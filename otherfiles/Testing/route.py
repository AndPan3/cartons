import json
import unittest
from itertools import product
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

import requests
from support import (
    BASE,
    CONTOURS,
    ENGINES,
    GEOMETRY,
    OPTIONS,
    POINTS,
    UA,
    RoutingCase,
    lookup,
    response,
)

import cartons
from cartons import route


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
                               options={"geojson": geojson, "trip": trip})
                self.check_request("osrm", "driving", trip=trip, geojson=geojson)
                self.assertEqual(result, data)

    def test_valhalla_services_geometry_and_costing(self):
        for trip, geojson, options in product((False, True), (False, True), (None, OPTIONS)):
            with self.subTest(trip=trip, geojson=geojson, options=options):
                data = ({"routes": [{"geometry": {"type": "LineString",
                                                  "coordinates": GEOMETRY}}]}
                        if geojson else {"trip": {"legs": [{"shape": "encoded"}]}})
                self.send.return_value = response(data)
                result = route(BASE, POINTS, " AUTO ", " Valhalla ", options={
                    "geojson": geojson, "trip": trip, "costing_options": options,
                })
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

    def test_osrm_matrix(self):
        data = {"durations": [[0, 12], [13, 0]], "distances": [[0, 95], [98, 0]]}
        self.send.return_value = response(data)
        self.assertEqual(route(BASE, POINTS[:2], "driving", options={"matrix": True}), data)
        req = self.send.call_args.args[0]
        self.assertEqual(req.method, "GET")
        self.assertEqual(req.url, BASE + "/table/v1/driving/8.54,47.37;7.58,47.55"
                         "?annotations=duration,distance")

    def test_valhalla_matrix_preserves_unreachable_pairs(self):
        rows = [[{"time": 0}, {"time": None}], [{"time": 9}, {"time": 0}]]
        self.send.return_value = response({"sources_to_targets": rows})
        opts = {"matrix": True, "costing_options": OPTIONS}
        result = route(BASE, POINTS[:2], "auto", "valhalla", opts)
        self.assertEqual(result["sources_to_targets"], rows)
        req = self.send.call_args.args[0]
        self.assertEqual((req.method, req.url), ("POST", BASE + "/sources_to_targets"))
        stops = [{"lon": x, "lat": y} for x, y in POINTS[:2]]
        self.assertEqual(json.loads(req.body), {
            "sources": stops, "targets": stops, "costing": "auto", "costing_options": OPTIONS,
        })

    def test_incompatible_matrix_options(self):
        for engine, profile in ENGINES:
            for option in ("trip", "geojson"):
                with self.subTest(engine=engine, option=option), self.assertRaises(ValueError):
                    route(BASE, POINTS, profile, engine, {"matrix": True, option: True})
        self.send.assert_not_called()


class HttpTests(RoutingCase):
    def test_outputs_and_timeout(self):
        result = response({"ok": True})
        result.reason, result.url, result.encoding = "OK", BASE, "utf-8"
        result.headers["Content-Type"] = "application/json"
        self.send.return_value = result
        expected = {
            "raw": result, "status": 200, "json": {"ok": True}, "text": '{"ok": true}',
            "bytes": b'{"ok": true}', "url": BASE, "encoding": "utf-8", "reason": "OK",
            "headers": {"Content-Type": "application/json"},
        }
        for output, value in expected.items():
            with self.subTest(output=output):
                self.assertEqual(cartons.request(" get ", BASE, output.upper()), value)
                self.assertEqual(self.send.call_args.kwargs["timeout"], 30)

    def test_request_options(self):
        cartons.request("post", BASE, params={"test": 1}, json={"x": 2},
                        headers={"X-Test": "abc"}, timeout=4)
        req = self.send.call_args.args[0]
        self.assertEqual((req.method, req.url), ("POST", BASE + "/?test=1"))
        self.assertEqual(json.loads(req.body), {"x": 2})
        self.assertEqual(req.headers["X-Test"], "abc")
        self.assertEqual(self.send.call_args.kwargs["timeout"], 4)

    def test_status_and_exception(self):
        self.send.return_value = response({}, 503)
        self.assertEqual(cartons.request("GET", BASE, "status"), 503)
        with self.assertRaises(requests.HTTPError):
            cartons.request("GET", BASE, "json")

    def test_unsupported_output(self):
        with self.assertRaises(ValueError):
            cartons.request("GET", BASE, "xml")
        self.send.assert_not_called()


class GeocodingTests(RoutingCase):
    def test_search(self):
        data = [{"lon": "8.54", "lat": "47.37"}]
        self.send.return_value = response(data)
        self.assertEqual(cartons.geocode(BASE, "Zürich", UA), data)
        self.assertEqual(cartons.geocode(BASE + "/", " Zürich ", UA, True, 8), POINTS[0])
        req = self.send.call_args.args[0]
        self.assertEqual(urlsplit(req.url).path, "/search")
        self.assertEqual(parse_qs(urlsplit(req.url).query),
                         {"q": ["Zürich"], "format": ["jsonv2"], "limit": ["1"]})
        self.assertEqual(req.headers["User-Agent"], UA)
        self.assertEqual(self.send.call_args.kwargs["timeout"], 8)

    def test_reverse(self):
        address = {"city": "Zürich"}
        data = {"display_name": "Zürich, CH", "address": address}
        self.send.return_value = response(data)
        self.assertEqual(cartons.reverse_geocode(BASE, POINTS[0], UA), data)
        self.assertEqual(cartons.reverse_geocode(BASE, POINTS[0], UA, True),
                         ("Zürich, CH", address))
        url = urlsplit(self.send.call_args.args[0].url)
        self.assertEqual(url.path, "/reverse")
        self.assertEqual(parse_qs(url.query),
                         {"lon": ["8.54"], "lat": ["47.37"], "format": ["jsonv2"]})

    def test_empty_results(self):
        for fn, value, empty in ((cartons.geocode, "Nowhere", []),
                                 (cartons.reverse_geocode, POINTS[0], {})):
            with self.subTest(fn=fn.__name__):
                self.send.return_value = response(empty)
                self.assertEqual(fn(BASE, value, UA), empty)
                with self.assertRaises(ValueError):
                    fn(BASE, value, UA, parse=True)

    def test_invalid_geocoding_arguments(self):
        for fn, args in (
            (cartons.geocode, (BASE, " ", UA)),
            (cartons.geocode, (BASE, "Bern", " ")),
            (cartons.reverse_geocode, (BASE, (8,), UA)),
            (cartons.reverse_geocode, (BASE, [8, 47], UA)),
            (cartons.geocode_route, (["Bern"], BASE, "driving", "osrm", {}, BASE, UA)),
        ):
            with self.subTest(fn=fn.__name__, args=args), self.assertRaises(ValueError):
                fn(*args)
        self.send.assert_not_called()

    @patch("time.sleep")
    def test_named_route(self, pause):
        data = {"routes": [{"geometry": "encoded"}]}
        self.send.side_effect = [lookup(0), lookup(1), response(data)]
        result = cartons.geocode_route(["Zürich", "Basel"], BASE, "auto", "valhalla",
                                       {}, BASE, UA, 9, 0.25)
        self.assertEqual(result, data)
        pause.assert_called_once_with(0.25)
        calls = self.send.call_args_list
        self.assertEqual([c.kwargs["timeout"] for c in calls], [9, 9, 30])
        self.assertEqual(json.loads(calls[-1].args[0].body)["locations"],
                         [{"lon": x, "lat": y} for x, y in POINTS[:2]])

    def test_isochrones(self):
        self.send.return_value = response(CONTOURS)
        self.assertEqual(cartons.isochrones(BASE, POINTS[0], "auto", [5, 10]), CONTOURS)
        req = self.send.call_args.args[0]
        self.assertEqual((req.method, req.url), ("POST", BASE + "/isochrone"))
        self.assertEqual(json.loads(req.body), {
            "locations": [{"lon": 8.54, "lat": 47.37}], "costing": "auto",
            "contours": [{"time": 5}, {"time": 10}], "polygons": True,
        })

    def test_named_isochrones(self):
        self.send.side_effect = [lookup(0), response(CONTOURS)]
        result = cartons.geocode_isochrones(BASE, "auto", [5, 10], BASE, "Zürich", UA, 7)
        self.assertEqual(result, CONTOURS)
        self.assertEqual(self.send.call_args_list[0].kwargs["timeout"], 7)
        self.assertEqual(json.loads(self.send.call_args.args[0].body)["locations"],
                         [{"lon": 8.54, "lat": 47.37}])

    def test_invalid_contours(self):
        for minutes in ([], [0], [5, -1]):
            with self.subTest(minutes=minutes), self.assertRaises(ValueError):
                cartons.isochrones(BASE, POINTS[0], "auto", minutes)
        self.send.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
