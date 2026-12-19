import requests
from .helpers import _check_coords

def route(
        base_url, 
        coords, 
        profile,
        engine = "osrm"):

        engine = engine.strip().lower()
        _check_coords(coords)

        if engine not in ("osrm", "valhalla"):
                raise ValueError(f"Unsupported Engine or typo: {engine}")
        
        profile = profile.strip().lower()

        osrm_api = f"{base_url}/route/v1/{profile}/{coords}"
        #dont check for profiles because people can add their profiles induvidually

def geocode(
        #Boilerplate: Im making route first
)