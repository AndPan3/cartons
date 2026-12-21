import requests
from .helpers import _check_coords
def route(
    base_url: str,
    coords: list,
    profile: str,
    engine: str = "osrm",
    options: dict | None = None
):
        base_url = base_url.rstrip("/")
        engine = engine.strip().lower()
        _check_coords(coords)

        if engine not in ("osrm", "valhalla"):
                raise ValueError(f"Unsupported Engine or typo: {engine}")
        
        profile = profile.strip().lower()

        formatted_coords = []
        for lon, lat in coords:
                prepared_coords = f"{lon},{lat}"
                formatted_coords.append(prepared_coords) 
        formatted_coords = ";".join(formatted_coords)

        if options is None:
                options = {}
        
        geojson = options.get("geojson",False)
        costing_options = options.get("costing_options",None)
        trip = options.get("trip",False)
        matrix = options.get("matrix",False)

        if trip and matrix:
                raise ValueError("Trip and matrix are mutually exclusive.")
        if matrix and geojson:
                raise ValueError("Matrices do not support GeoJSON.")

        if engine == "osrm":
                service = "route"
                additions = "overview=full"
                if geojson:
                        additions = "overview=full&geometries=geojson"
                if trip:
                        service = "trip"
                if matrix:
                        service = "table"
                        additions = "annotations=duration,distance"
                osrm_api = f"{base_url}/{service}/v1/{profile}/{formatted_coords}?{additions}"
                timeout = 30
                result = requests.get(osrm_api,timeout=timeout)
                result.raise_for_status()
                json_result = result.json()
                return json_result

        elif engine == "valhalla":


                locations = []
                costing = profile
                payload = {
                        "locations": locations,
                        "costing": costing
                }
                if geojson:
                        payload["format"] = "osrm"
                        payload["shape_format"] = "geojson"
                if costing_options != None:
                        payload["costing_options"]=costing_options
                if trip:
                        valhalla_api = f"{base_url}/optimized_route"
                elif matrix:
                        payload["sources"] = locations
                        payload["targets"] = locations
                        del payload["locations"]
                        valhalla_api = f"{base_url}/sources_to_targets"
                else:
                        valhalla_api = f"{base_url}/route"

                for lon, lat in coords:
                        lonlat = {"lon": lon, "lat": lat}
                        locations.append(lonlat)
                
                result = requests.post(valhalla_api,json=payload, timeout=30)
                result.raise_for_status()
                json_result = result.json()
                return json_result
        #dont check for profiles because people can add their profiles induvidually
        # Yo me like 2 weeks ago. WE ARE checking profiles (just if its a typo :pleading_face:)

def request(method : str ,url : str , output: str = "raw", **kwargs):
        method = method.strip().upper()
        output = output.strip().lower()
        url = url.strip()
        if "timeout" not in kwargs:
                kwargs["timeout"] = 30

        if output not in (
                "raw", "json", "text", "bytes", "status",
                "url", "reason", "headers", "encoding", "croatia"
        ):
                raise ValueError(f"Unsupported output: {output}")

        if output == "croatia":
                response = "Yo Croatia!"
                return response

        response = requests.request(method,url,**kwargs)
        response.raise_for_status()
        if output == "json":
                response = response.json()
        if output == "text":
                response = response.text
        if output == "bytes":
                response = response.content
        if output == "status":
                response = response.status_code
        if output == "url":
                response = response.url
        if output == "reason":
                response = response.reason
        if output == "headers":
                response = response.headers
        if output == "encoding":
                response = response.encoding
        return response
def geocode():
        pass