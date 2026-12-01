from routingpy import OSRM
from .helpers import Coordinates, _check_coords

def route(base_url,
        coords: Coordinates,
        osrm_profile: str):
    router = OSRM(base_url=base_url)
    _check_coords(coords)    
    route = router.directions(
        overview = "full",
        profile = osrm_profile,
        locations = coords
    )
    return route