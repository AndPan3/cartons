import requests
from .helpers import _check_coords
def route(
        base_url, 
        coords, 
        profile,
        engine = "osrm",
        geojson =  False,
        costing_options = None):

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

        osrm_api = f"{base_url}/route/v1/{profile}/{formatted_coords}?overview=full"

        if engine == "osrm":
                if geojson:
                        osrm_api = f"{base_url}/route/v1/{profile}/{formatted_coords}?geometries=geojson&overview=full"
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
                valhalla_api = f"{base_url}/route"

                for lon, lat in coords:
                        lonlat = {"lon": lon, "lat": lat}
                        locations.append(lonlat)
                
                result = requests.post(valhalla_api,json=payload, timeout=30)
                result.raise_for_status()
                json_result = result.json()
                return json_result
        #dont check for profiles because people can add their profiles induvidually

def geocode():
        pass