from .http import route
import folium
from .helpers import Coordinates, _to_folium, _markers, _check_coords

def map_route(
        base_url, 
        coords: Coordinates, 
        osrm_profile: str,
        color:str, weight:int,
        tiles:str,attribution:str,
        engine = "osrm",
        marker: bool= True):

    
    getroute=route(base_url, coords, osrm_profile, engine, {"geojson":True})
    routecoords = getroute["routes"][0]["geometry"]["coordinates"]

    foliummarkercoords = _to_folium(coords)
    foliumcoords = _to_folium(routecoords) 
    #create_map
    m = folium.Map(
        tiles=tiles,
        attr=attribution,
        control_scale=True,
    )
    _markers(marker, foliummarkercoords, m)
    
    folium.PolyLine(
        foliumcoords,
        color=color,
        weight=weight
    ).add_to(m)
    m.fit_bounds(foliumcoords)
    return m

def draw(
        coords: Coordinates, 
        color="blue", 
        weight=5,
        tiles="https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp",
        attribution="© MIERUNE"):

    _check_coords(coords)
    foliumcoords = _to_folium(coords) 
    mc = folium.Map(
        zoom_start=2,
        tiles=tiles,
        attr=attribution,
        control_scale=True,
    )

    folium.PolyLine(
        foliumcoords,
        color=color,
        weight=weight
    ).add_to(mc)
    mc.fit_bounds(foliumcoords)

    return mc

def quick_map(
        base_url,
        coords: Coordinates,
        osrm_profile: str,
        engine = "osrm",
):
    getroute=route(base_url,
                    coords,
                    osrm_profile,
                    engine,
                    {"geojson" : True})

    routecoords = getroute["routes"][0]["geometry"]["coordinates"]
    foliumcoords = _to_folium(routecoords)
    sm = folium.Map(
        tiles="https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp",
        attr="Copyright: © MIERUNE",
        control_scale=True,

    )

    folium.PolyLine(
        foliumcoords,
        color="red",
        weight=5
    ).add_to(sm)
    sm.fit_bounds(foliumcoords)
    return sm
