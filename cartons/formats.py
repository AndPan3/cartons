from .http import route
from shapely import LineString
from .helpers import Coordinates
from shapely import to_geojson

def line_string_route(
                    base_url: str,
                    coords: Coordinates, 
                    profile: str,
                    engine = "osrm",
                    costing_options = None):

    LineStringroute = route(base_url, coords, profile, engine, geojson=True, costing_options=costing_options)
    LineStringcoords = LineStringroute["routes"][0]["geometry"]["coordinates"]
    linestring = LineString(LineStringcoords)
    return linestring

def geo_json_geometry(
        base_url: str,
        coords: Coordinates, 
        profile: str,
        engine = "osrm",
        costing_options = None):
    linestring = line_string_route(base_url, coords, profile,engine,costing_options)
    geojsongeometry = to_geojson(linestring)
    return geojsongeometry