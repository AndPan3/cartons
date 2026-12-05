from .routing import route
from shapely import LineString
from .helpers import Coordinates
from shapely import to_geojson

def routing(coords: Coordinates, osrm_profile: str, base_url: str):
    getroute=route(base_url, coords, osrm_profile)
    return getroute

def line_string_route(
                    base_url: str,
                    coords: Coordinates, 
                    osrm_profile: str):
    LineStringroute = route(base_url, coords, osrm_profile)
    LineStringcoords = LineStringroute.geometry
    linestring = LineString(LineStringcoords)
    return linestring

def geo_json_geometry(
        base_url: str,
        coords: Coordinates, 
        osrm_profile: str):
    linestring = line_string_route(base_url, coords, osrm_profile)
    geojsongeometry = to_geojson(linestring)
    return geojsongeometry