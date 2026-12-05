from routingpy import OSRM
from .helpers import Coordinates, _check_coords

def route(base_url,
        coords: Coordinates,
        osrm_profile: str):
    _check_coords(coords)    
    router = OSRM(base_url=base_url)
    route = router.directions(
        overview = "full",
        profile = osrm_profile,
        locations = coords
    )
    return route