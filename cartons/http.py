import requests
from .helpers import _check_coords
def route(
        base_url, 
        coords, 
        profile,
        engine = "osrm",
        geojson =  False,
        costing_options = None,
        trip = False):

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


        if engine == "osrm":
                service = "route"
                additions = "overview=full"
                if geojson:
                        additions = "overview=full&geometries=geojson"
                if trip:
                        service = "trip"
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

def geocode():
        pass