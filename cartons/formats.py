from .http import route
from .helpers import Coordinates, _check_coords

from shapely.geometry import LineString, Point
from shapely.ops import split as shapely_split
from shapely import to_wkt, to_wkb, to_geojson, to_ragged_array

import shapely
import warnings

def line_string_route(
    base_url: str,
    coords: Coordinates,
    profile: str,
    engine: str = "osrm",
    options: dict | None = None
):
    if options is None:
        options = {}

    options = options.copy()
    options["geojson"] = True

    LineStringroute = route(base_url, coords, profile, engine, options)
    if engine.lower().strip() == "osrm" and options.get("trip", False):
        LineStringcoords = LineStringroute["trips"][0]["geometry"]["coordinates"]
    else:
        LineStringcoords = LineStringroute["routes"][0]["geometry"]["coordinates"]
    linestring = LineString(LineStringcoords)
    return linestring

def geo_json_geometry(
    base_url: str,
    coords: Coordinates,
    profile: str,
    engine: str = "osrm",
    options: dict | None = None
):
    if options is None:
        options = {}

    options = options.copy()
    options["geojson"] = True

    LineStringroute = route(base_url, coords, profile, engine, options)
    if engine.lower().strip() == "osrm" and options.get("trip", False):
        LineStringcoords = LineStringroute["trips"][0]["geometry"]["coordinates"]
    else:
        LineStringcoords = LineStringroute["routes"][0]["geometry"]["coordinates"]
    linestring = LineString(LineStringcoords)
    geojsongeometry = to_geojson(linestring)
    return geojsongeometry

def route_export(
    base_url: str,
    coords: Coordinates,
    profile: str,
    engine: str = "osrm",
    options: dict | None = None,
    format = "wkt"
):

    format = format.lower().strip()
    if format not in ("wkt", "wkb", "geojson", "ragged_array", "hex_wkb"):
        raise ValueError(f"Filetype {format} not supported.")
        
    linestring = line_string_route(base_url, coords, profile, engine, options)
    if format == "wkt":
        return to_wkt(linestring)
    if format == "wkb":
        return to_wkb(linestring)
    if format == "geojson":
        return to_geojson(linestring)
    if format == "ragged_array":
        return to_ragged_array([linestring])
    if format == "hex_wkb":
        return to_wkb(linestring, hex=True)
    
def simplify(coords, tolerance):
    _check_coords(coords)
    if isinstance(tolerance, (int, float)):
        if tolerance <=0:
            raise ValueError("Tolerance must be above 0")
        else:
            linestring = LineString(coords)
            return linestring.simplify(tolerance, preserve_topology=True)
    else:
        raise ValueError("Tolerance must be an integer or float")

def bounds(coords):
    _check_coords(coords)
    linestring = LineString(coords)
    return shapely.bounds(linestring).tolist()

def centroid(coords):
    _check_coords(coords)
    linestring = LineString(coords)
    return shapely.centroid(linestring)

def buffer(coords, radius, single_sided = False):
    _check_coords(coords)
    linestring = LineString(coords)
    return shapely.buffer(linestring,radius, single_sided=single_sided)

def intersects(routes):
    if len(routes) > 2:
        warnings.warn("Only two routes are supported. Using the first two.", stacklevel=2)
    if len(routes) < 2:
        raise ValueError("You need to have at least 2 routes.")
    _check_coords(routes[0])
    _check_coords(routes[1])
    return bool(shapely.intersects(LineString(routes[0]), LineString(routes[1])))

def distance(routes):
    if len(routes) > 2:
        warnings.warn("Only two routes are supported. Using the first two.", stacklevel=2)
    if len(routes) < 2:
        raise ValueError("You need to have at least 2 routes.")
    _check_coords(routes[0])
    _check_coords(routes[1])
    return float(shapely.distance(LineString(routes[0]), LineString(routes[1])))

def length(coords):
    _check_coords(coords)
    linestring = LineString(coords)
    return shapely.length(linestring)

def reverse(coords):
    _check_coords(coords)
    linestring = LineString(coords)
    return shapely.reverse(linestring)

def split(coords,splitter):
    _check_coords(coords)
    if splitter not in coords:
        raise ValueError("Splitter must be a coord in coords")
    else:
        return shapely_split(LineString(coords),Point(splitter))

def point(coord):
    return Point(coord)

def linestring(coords):
    _check_coords(coords)
    return LineString(coords)