import requests
from .helpers import _check_coords
import time

# questions? check our reddit community out at https://www.reddit.com/r/cartonspython/

def route(
    base_url: str,
    coords: list,
    profile: str,
    engine: str = "osrm",
    options: dict | None = None
):
        base_url = base_url.strip().rstrip("/")
        engine = engine.strip().lower()
        _check_coords(coords)

        if engine not in ("osrm", "valhalla"):
                raise ValueError(f"Cartons: Unsupported Engine or typo: {engine}")
        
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
                raise ValueError("Cartons: Trip and matrix are mutually exclusive.")
        if matrix and geojson:
                raise ValueError("Cartons: Matrices do not support GeoJSON.")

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
def request(method : str ,url : str, output: str = "raw", **kwargs):
        method = method.strip().upper()
        output = output.strip().lower()
        url = url.strip()
        if "timeout" not in kwargs:
                kwargs["timeout"] = 30

        if output not in (
                "raw", "json", "text", "bytes", "status",
                "url", "reason", "headers", "encoding", "croatia"
        ):
                raise ValueError(f"Cartons: Unsupported output: {output}")
        if output == "croatia":
                return "Yo Croatia!"
        response = requests.request(method,url,**kwargs)
        if output != "status":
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

def isochrones(base_url :str ,coords : tuple,profile,minutes:list):
        _check_coords([coords], y=False)
        if len(coords) != 2:
                raise ValueError("Cartons: Expected (lon, lat).")

        if not minutes or any(m <= 0 for m in minutes):
                raise ValueError("Cartons: Minutes must be positive.")

        base_url = base_url.strip().rstrip("/") + "/isochrone"
        payload = {
                "locations": [{"lon": coords[0], "lat": coords[1]}],
                "costing" : profile,
                "contours" : [{"time" : m} for m in minutes],
                "polygons": True
        }
        return request("post", base_url,"JSON",json=payload)

def geocode_isochrones(
                valhalla_base_url: str,
                valhalla_profile :str,
                valhalla_minutes :list,

                nominatim_base_url : str,
                location: str,
                user_agent : str,
                nominatim_timeout : int = 30
):
        geocode_result = geocode(nominatim_base_url,location,user_agent,True,timeout = nominatim_timeout)
        isochrones_result = isochrones(valhalla_base_url,geocode_result,valhalla_profile,valhalla_minutes)
        return isochrones_result

def _basic_geocode(base_url: str, location : str | tuple, user_agent : str, parse = False, timeout : int = 30, endpoint:str = "search",params: dict | None = None ):
        base_url = base_url.strip().rstrip("/")
        if isinstance(location, str):
                location = location.strip()
        endpoint = endpoint.strip().strip("/").lower()
        user_agent = user_agent.strip()

        base_url = base_url + "/" + endpoint

        if location == "":
                raise ValueError("Cartons: Location is not allowed to be blank")
        
        if params is None:
                params = {
                        "q": location,
                        "format": "jsonv2",
                        "limit": 1
                }

        if user_agent == "":
                raise ValueError(f"Cartons: User Agent MUST be descriptive of your project by the standards of https://operations.osmfoundation.org/policies/nominatim/?utm_source=cartons_python_project ")
        
        headers = {
                "User-Agent" : user_agent
        }
        if endpoint not in ("search", "reverse"):
                raise ValueError(f"Cartons: endpoint {endpoint} must be search or reverse")
        result = requests.get(base_url,params = params, headers = headers, timeout = timeout)
        result.raise_for_status()
        result = result.json()

        if endpoint == "search":
                if parse == False:
                        return result
                if parse == True:
                        if not result:
                                raise ValueError("Cartons: Geocoding result is empty")
                        lat = float(result[0]["lat"])
                        lon = float(result[0]["lon"])
                        result = (lon,lat)
                        return result
        if endpoint == "reverse":
                if parse == False:
                        return result
                if parse == True:
                        if not result:
                                raise ValueError("Cartons: Geocoding result is empty")
                        readable_address = result["display_name"]
                        addres_dictionary = result["address"]
                        return readable_address, addres_dictionary

def geocode(base_url : str, location : str, user_agent : str, parse = False, timeout: int = 30):
        result = _basic_geocode(base_url,location,user_agent, parse, timeout = timeout,endpoint="search")
        return result

def reverse_geocode(base_url : str, coord : tuple, user_agent : str, parse = False, timeout: int = 30):
        _check_coords([coord], y=False)
        if not isinstance (coord,tuple):
                raise ValueError("Cartons: Coords must be a Tuple.")
        if len(coord) != 2:
                raise ValueError("Cartons: Coord must contain exactly two values (lon, lat).")
        params = {
                "lon": coord[0],
                "lat": coord[1],
                "format": "jsonv2"
        }
        result = _basic_geocode(base_url, coord, user_agent, parse, timeout=timeout, endpoint="reverse", params=params)
        return result
def geocode_route(
                requested_waypoints:list,

                routing_base_url: str,
                routing_profile: str,
                routing_engine : str,
                routing_options: dict,

                geocoding_base_url : str,  
                geocoding_user_agent : str, 
                geocoding_timeout: int = 30,
                geocoding_interval:float = 1.0,

):

        if len(requested_waypoints) < 2:
                raise ValueError("Cartons: At least two waypoints are required.")

        if geocoding_interval < 0:
                raise ValueError("Cartons: Geocoding interval cannot be negative.")

        geocoded_coords = []

        for index, locations in enumerate(requested_waypoints):
                new_coords = geocode(geocoding_base_url,locations,geocoding_user_agent,parse=True,timeout=geocoding_timeout)
                geocoded_coords.append(new_coords)
                if index != len(requested_waypoints) - 1:
                        time.sleep(geocoding_interval)


        route_result = route(routing_base_url,geocoded_coords,routing_profile,routing_engine,routing_options)
        return route_result
def snap(
        base_url : str,
        coords : list,
        profile : str,
        engine : str = "valhalla"
):
        base_url = base_url.strip().rstrip("/")
        engine = engine.lower().strip()
        if len(coords) == 1:
                _check_coords(coords, y=False)
        else:
                _check_coords(coords)
        if engine == "valhalla":
                url = f"{base_url}/locate"
                payload = {
                        "locations": [
                        {"lon": lon, "lat": lat}
                        for lon, lat in coords
                        ],
                        "costing" : profile,
                        "verbose" : True
                }
                result = request("POST", url, "json", json=payload)
                return result
        if engine == "osrm":
                results = []
                for lon, lat in coords:
                        url = f"{base_url}/nearest/v1/{profile}/{lon},{lat}?number=1"
                        results.append(request("get",url,"json"))
                return results
        else:
                raise ValueError("cartons: Unsupported engine | only OSRM or Valhalla")
        #TODO: STANDARDIZE RESPONSE FORMATS