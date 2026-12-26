import folium
from collections.abc import Sequence
import requests

# questions? check our reddit community out at https://www.reddit.com/r/cartonspython/

def _to_folium(coords):
    return [[lat, lon] for lon, lat in coords]

def _markers(marker: bool, foliumcoords, m):
    if marker:
        for coordinates in foliumcoords:
            folium.Marker(location=coordinates).add_to(m)

    
def _check_coords(coords, y = True):
    if y == True:
        if len (coords)<2:
            raise ValueError("At least 2 coordinates are required.")
    if y == False:
        if len (coords) != 1:
            raise ValueError("Only 1 coordinate.")
    for lon, lat in coords:
        if lat is True or lat is False:
            raise ValueError("Latitude and Longitude must be numeric values.")
        if lon is True or lon is False:
            raise ValueError("Latitude and Longitude must be numeric values.")

        if not isinstance(lon, (int,float)):
            raise ValueError("Longitude must be an integer or float.")
        if not isinstance(lat, (int,float)):
            raise ValueError("Latitude must be an integer or float.")

        if not (-180 <= lon <= 180):
            raise ValueError("Longitude must be between -180 and 180 degrees.")
        if not (-90 <= lat <= 90):
            raise ValueError("Latitude must be between -90 and 90 degrees.")

#HTTP REQUEST
def request(url: str, params:dict):
    response = requests.get(url, params=params)
    return response.json()

Coordinate = Sequence[float]
Coordinates = Sequence[Coordinate]