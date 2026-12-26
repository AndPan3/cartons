import requests
import osm2geojson
from .formats import bounds
from .helpers import _check_coords

def _osm_request(
    query_area : str,
    tags: dict | None = None,
    json : bool = True,
    element : str = "nwr",
    timeout : int = 30,
    endpoint : str = "https://overpass-api.de/api/interpreter"
):
    endpoint = endpoint.strip().rstrip("/")
    element = element.lower().strip()
    if element not in ("node", "way", "relation", "nwr"):
        raise ValueError("cartons: Invalid OSM element type")

    if not isinstance(timeout, int) or timeout <= 0:
        raise ValueError("cartons: Timeout must be a positive integer")
    if type(timeout) is not int:
        raise ValueError("cartons: timeout must be an int")

    query_tag = []
    if tags is not None:
        for key, value in tags.items():
            key = str(key).replace("\\", "\\\\").replace('"', '\\"')
            if value is None:
                tag = f'["{key}"]'

            else:
                value = str(value).replace("\\", "\\\\").replace('"', '\\"')
                tag = f'["{key}"="{value}"]'
            query_tag.append(tag)

    query_tag = "".join(query_tag)

    query = f"[out:json][timeout:{timeout}]; {element} {query_tag} ({query_area}); out geom;"

    data = {
        "data" : query
    }
    headers = {"User-Agent": "cartons (https://github.com/AndPan3/cartons) | Note: Probably not dev but users."}
    request = requests.post(endpoint,data=data, timeout = timeout + 10, headers=headers)
    request.raise_for_status()
    if json:
        request = request.json()
    return request


def osm_bbox(
    bbox : list | tuple,
    tags: dict | None = None,
    json : bool = True,
    element : str = "nwr",
    timeout : int = 30,
    endpoint : str = "https://overpass-api.de/api/interpreter"
):
    if len(bbox) != 4:
        raise ValueError("cartons: Bounding box must contain four coordinates")
    west = bbox[0]
    south = bbox[1]
    east = bbox[2]
    north = bbox[3]
    if not (-180 <= west <= 180 and -180 <= east <= 180):
        raise ValueError("cartons: Invalid longitude bounds")

    if not (-90 <= south < north <= 90):
        raise ValueError("cartons: Invalid latitude bounds")

    query_bbox = f"{south},{west},{north},{east}"

    return _osm_request(query_bbox, tags, json=json, element=element, timeout=timeout, endpoint=endpoint)


def osm_coords(
    coords: list,
    tags: dict | None = None,
    json : bool = True,
    element : str = "nwr",
    timeout : int = 30,
    endpoint : str = "https://overpass-api.de/api/interpreter"
):
    _check_coords(coords)
    bbox = bounds(coords)
    result = osm_bbox(bbox,tags,json = json, element = element, timeout = timeout, endpoint=endpoint )
    return result


def osm_radius(
    coords: list | tuple,
    radius: int | float,
    tags: dict | None = None,
    json: bool = True,
    element: str = "nwr",
    timeout: int = 30,
    endpoint: str = "https://overpass-api.de/api/interpreter"
):
    _check_coords([coords],False)

    if not isinstance(radius, (int, float)) or radius <= 0:
        raise ValueError("cartons: Radius must be positive")
    query_area= f"around:{radius},{coords[1]},{coords[0]}"
    return _osm_request(query_area=query_area,tags=tags,json=json,element=element,timeout=timeout,endpoint=endpoint)
    
def osm_geojson(data: dict):
    return osm2geojson.json2geojson(data)