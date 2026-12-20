from .http import route
from .helpers import Coordinates
from shapely import to_wkt, to_wkb, to_geojson, to_ragged_array, LineString, simplify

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
    if isinstance(tolerance, (int, float)):
        if tolerance =<0:
            raise ValueError("Tolerance must be above 0")
        else:
            linestring = LineString(coords)
            return linestring.simplify(tolerance, preserve_topology=True)
    else:
        raise ValueError("Tolerance must be an integer or float")
