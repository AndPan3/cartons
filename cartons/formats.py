from .http import route
from .helpers import Coordinates, _check_coords

from shapely.geometry import LineString, Point
from shapely.ops import split as shapely_split
from shapely import to_wkt, to_wkb, to_geojson, to_ragged_array

import shapely
import warnings

# questions? check our reddit community out at https://www.reddit.com/r/cartonspython/

def linestring(coords):
    _check_coords(coords)
    return LineString(coords)

def linestring_route(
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
    ls = linestring(LineStringcoords)
    return ls

def geojson_geometry(
    base_url: str,
    coords: Coordinates,
    profile: str,
    engine: str = "osrm",
    options: dict | None = None
):
    ls = linestring_route(base_url, coords, profile, engine, options)
    geojsongeometry = to_geojson(ls)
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

    ls = linestring_route(base_url, coords, profile, engine, options)
    if format == "wkt":
        return to_wkt(ls)
    if format == "wkb":
        return to_wkb(ls)
    if format == "geojson":
        return to_geojson(ls)
    if format == "ragged_array":
        return to_ragged_array([ls])
    if format == "hex_wkb":
        return to_wkb(ls, hex=True)

def simplify(coords, tolerance):
    ls = linestring(coords)
    if isinstance(tolerance, (int, float)):
        if tolerance <= 0:
            raise ValueError("Tolerance must be above 0")
        else:
            return ls.simplify(tolerance, preserve_topology=True)
    else:
        raise ValueError("Tolerance must be an integer or float")

def bounds(coords):
    ls = linestring(coords)
    return shapely.bounds(ls).tolist()

def centroid(coords):
    ls = linestring(coords)
    return shapely.centroid(ls)

def buffer(coords, radius, single_sided = False):
    ls = linestring(coords)
    return shapely.buffer(ls, radius, single_sided=single_sided)

def intersects(routes):
    if len(routes) > 2:
        warnings.warn("Only two routes are supported. Using the first two.", stacklevel=2)
    if len(routes) < 2:
        raise ValueError("You need to have at least 2 routes.")
    ls1 = linestring(routes[0])
    ls2 = linestring(routes[1])
    return bool(shapely.intersects(ls1, ls2))

def distance(routes):
    if len(routes) > 2:
        warnings.warn("Only two routes are supported. Using the first two.", stacklevel=2)
    if len(routes) < 2:
        raise ValueError("You need to have at least 2 routes.")
    ls1 = linestring(routes[0])
    ls2 = linestring(routes[1])
    return float(shapely.distance(ls1, ls2))

def length(coords):
    ls = linestring(coords)
    return shapely.length(ls)

def reverse(coords):
    ls = linestring(coords)
    return shapely.reverse(ls)

def split(coords, splitter):
    ls = linestring(coords)
    if splitter not in coords:
        raise ValueError("Splitter must be a coord in coords")
    else:
        return shapely_split(ls, Point(splitter))

def point(coord):
    return Point(coord)