import json
import unittest
from unittest.mock import patch

import folium
from support import (
    ATTRIBUTION,
    BASE,
    CONTOURS,
    ENGINES,
    GEOMETRY,
    POINTS,
    TILES,
    UA,
    RoutingCase,
    lookup,
    response,
)

import cartons
from cartons import map_route


class MapRouteTests(RoutingCase):
    def test_markers_follow_stops_and_line_follows_geometry(self):
        for engine, profile in ENGINES:
            for marker in (True, False):
                with self.subTest(engine=engine, marker=marker):
                    result = map_route(BASE, POINTS, osrm_profile=profile,
                                       color="purple", weight=7, tiles=TILES,
                                       attribution=ATTRIBUTION, engine=engine,
                                       marker=marker)
                    self.check_request(engine, profile)
                    self.check_map(result, GEOMETRY, "purple", 7, TILES,
                                   POINTS if marker else [])
                    self.assertIn("MIERUNE", result.get_root().render())

    def test_route_tooltip(self):
        for engine, profile in ENGINES:
            for tooltip in ("Named route", ""):
                with self.subTest(engine=engine, tooltip=tooltip):
                    result = map_route(BASE, POINTS, profile, "blue", 5, TILES,
                                       ATTRIBUTION, engine=engine, tooltip=tooltip)
                    self.check_request(engine, profile)
                    html = result.get_root().render()
                    if tooltip:
                        self.assertIn(tooltip, html)
                    else:
                        self.assertNotIn(".bindTooltip(", html)

    def test_invalid_latitude(self):
        with self.assertRaises(ValueError):
            map_route(BASE, [(7, 91), (8, 48)], "driving", "blue", 5, TILES, ATTRIBUTION)
        self.send.assert_not_called()

    @patch("time.sleep")
    def test_geocoded_markers(self, pause):
        self.send.side_effect = [lookup(0), lookup(1)]
        result = cartons.map_geocode(TILES, ATTRIBUTION, BASE, ["Zürich", "Basel"], UA,
                                     geocoding_interval=0.5)
        pause.assert_called_once_with(0.5)
        markers = [layer for layer in result._children.values()
                   if isinstance(layer, folium.Marker)]
        self.assertEqual([marker.location for marker in markers],
                         [[47.37, 8.54], [47.55, 7.58]])
        self.assertEqual(
            [next(t.text for t in marker._children.values() if isinstance(t, folium.Tooltip))
             for marker in markers],
            ["Zürich", "Basel"],
        )
        html = result.get_root().render()
        for token in (TILES, "Zürich", "Basel"):
            self.assertIn(token, html)

    def test_geocoded_routes_and_trips(self):
        for engine, profile in ENGINES:
            for trip in (False, True):
                with self.subTest(engine=engine, trip=trip):
                    key = "trips" if trip and engine == "osrm" else "routes"
                    geometry = {"type": "LineString", "coordinates": GEOMETRY}
                    route = response({key: [{"geometry": geometry}]})
                    self.send.side_effect = [lookup(0), lookup(1), route]
                    opts = {"trip": trip}
                    result = cartons.map_geocode_route(
                        ["Zürich", "Basel"], BASE, profile, engine, opts, "blue", 5,
                        TILES, ATTRIBUTION, BASE, UA, geocoding_interval=0,
                    )
                    self.assertEqual(opts, {"trip": trip})
                    self.check_map(result, GEOMETRY, "blue", 5, TILES)
                    self.assertIn("Zürich → Basel", result.get_root().render())
                    req = self.send.call_args.args[0]
                    if engine == "osrm":
                        self.assertIn("geometries=geojson", req.url)
                    else:
                        self.assertEqual(json.loads(req.body)["shape_format"], "geojson")

    def test_geocoded_route_tooltip_disabled(self):
        self.send.side_effect = [
            lookup(0), lookup(1),
            response({"routes": [{"geometry": {"type": "LineString", "coordinates": GEOMETRY}}]}),
        ]
        result = cartons.map_geocode_route(
            ["Zürich", "Basel"], BASE, "driving", "osrm", {}, "blue", 5,
            TILES, ATTRIBUTION, BASE, UA, geocoding_interval=0, tooltip=False,
        )
        self.assertNotIn(".bindTooltip(", result.get_root().render())

    def test_isochrone_maps(self):
        for named in (False, True):
            with self.subTest(named=named):
                self.send.side_effect = ([lookup(0)] if named else []) + [response(CONTOURS)]
                if named:
                    result = cartons.map_geocode_isochrones(
                        BASE, "Zürich", "auto", [5, 10], TILES, ATTRIBUTION, BASE, UA,
                    )
                else:
                    result = cartons.map_isochrones(
                        BASE, POINTS[0], "auto", [5, 10], TILES, ATTRIBUTION,
                    )
                layers = result._children.values()
                markers = [x.location for x in layers if isinstance(x, folium.Marker)]
                self.assertEqual(markers, [[47.37, 8.54]])
                polygons, = [x for x in layers if isinstance(x, folium.GeoJson)]
                self.assertEqual([f["properties"]["contour"] for f in polygons.data["features"]],
                                 [5, 10])
                html = result.get_root().render()
                for token in (TILES, "MIERUNE", "Minutes", "fitBounds", "#00aaff"):
                    self.assertIn(token, html)


if __name__ == "__main__":
    unittest.main(verbosity=2)
