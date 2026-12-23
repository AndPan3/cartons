"""Offline routing fixtures. Only intercept the last step before network I/O."""
import json
from unittest import TestCase
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

import folium
from requests import Response

TILES = "https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp"
ATTRIBUTION = "© MIERUNE"
BASE = "https://routing.invalid"
POINTS = [(8.54, 47.37), (7.58, 47.55), (8.3, 47.05), (7.94, 47.28)]
GEOMETRY = [[8.541, 47.371], [8.1, 47.48], [7.58, 47.55],
            [8.3, 47.05], [7.941, 47.281]]
OPTIONS = {"auto": {"use_highways": 0.0, "use_tolls": 0.0}}
ENGINES = [("osrm", "driving"), ("valhalla", "auto")]


def response(data, status=200):
    result = Response()
    result.status_code = status
    result._content = json.dumps(data).encode()
    return result


UA = "cartons-tests/1.0"
CONTOURS = {
    "type": "FeatureCollection",
    "features": [
        {
            "type": "Feature",
            "properties": {"color": "#00aaff", "contour": minutes},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[[8.54 - delta, 47.36], [8.54 + delta, 47.36],
                                 [8.54, 47.37 + delta], [8.54 - delta, 47.36]]],
            },
        }
        for minutes, delta in ((5, 0.02), (10, 0.04))
    ],
}


def lookup(index):
    lon, lat = POINTS[index]
    return response([{"lon": str(lon), "lat": str(lat)}])


class RoutingCase(TestCase):
    def setUp(self):
        transport = patch("requests.sessions.Session.send")
        self.send = transport.start()
        self.addCleanup(transport.stop)
        self.send.return_value = response({
            "code": "Ok",
            "routes": [{"geometry": {"type": "LineString", "coordinates": GEOMETRY}}],
        })

    def check_request(self, engine, profile, *, geojson=True, trip=False, options=None):
        self.send.assert_called_once()
        request = self.send.call_args.args[0]
        self.assertEqual(self.send.call_args.kwargs["timeout"], 30)
        url = urlsplit(request.url)
        self.assertEqual(url.netloc, "routing.invalid")
        if engine == "osrm":
            self.assertEqual(request.method, "GET")
            service = "trip" if trip else "route"
            self.assertEqual(url.path, f"/{service}/v1/{profile}/"
                             "8.54,47.37;7.58,47.55;8.3,47.05;7.94,47.28")
            query = {"overview": ["full"]}
            if geojson:
                query["geometries"] = ["geojson"]
            self.assertEqual(parse_qs(url.query, keep_blank_values=True), query)
        else:
            self.assertEqual(request.method, "POST")
            self.assertEqual(url.path, "/optimized_route" if trip else "/route")
            self.assertEqual(request.headers["Content-Type"], "application/json")
            payload = {
                "locations": [{"lon": x, "lat": y} for x, y in POINTS],
                "costing": profile,
            }
            if geojson:
                payload.update(format="osrm", shape_format="geojson")
            if options is not None:
                payload["costing_options"] = options
            self.assertEqual(json.loads(request.body), payload)
        self.send.reset_mock()

    def check_map(self, result, coords, color, weight, tiles, markers=()):
        self.assertIsInstance(result, folium.Map)
        children = list(result._children.values())
        line, = [c for c in children if isinstance(c, folium.PolyLine)]
        bounds, = [c for c in children if isinstance(c, folium.FitBounds)]
        expected = [[y, x] for x, y in coords]
        self.assertEqual(line.locations, expected)
        self.assertEqual(bounds.bounds, expected)
        self.assertEqual(line.options["color"], color)
        self.assertEqual(line.options["weight"], weight)
        self.assertEqual([c.location for c in children if isinstance(c, folium.Marker)],
                         [[y, x] for x, y in markers])
        self.assertTrue(any(isinstance(c, folium.TileLayer) and tiles in c.tiles
                            for c in children))
        self.assertIn("L.polyline", result.get_root().render())
