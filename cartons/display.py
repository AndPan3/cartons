from .http import route
import folium
import time
from .helpers import Coordinates, _to_folium, _markers, _check_coords
from .http import geocode, geocode_route, geocode_isochrones, isochrones

# questions? check our reddit community out at https://www.reddit.com/r/cartonspython/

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

def map_geocode(
        tiles:str,
        attribution:str,        

        base_url : str,
        locations : list[str],
        user_agent : str,
        timeout : int = 30,
        geocoding_interval : float = 1.0
):

    geocoded_coords = []
    if not locations:
        raise ValueError("Cartons: At least one location is required.")

    if geocoding_interval < 0:
        raise ValueError("Cartons: Geocoding interval cannot be negative.")
    for index, location in enumerate(locations):
            new_coords = geocode(base_url,location,user_agent,parse=True,timeout=timeout)
            geocoded_coords.append(new_coords)
            if index != len(locations) - 1:
                    time.sleep(geocoding_interval)
    
    mc = folium.Map(
        tiles = tiles,
        attr = attribution,
        control_scale = True
    )

    geocoded_coords = _to_folium(geocoded_coords)

    for coord in geocoded_coords:
        folium.Marker(coord).add_to(mc)
    mc.fit_bounds(geocoded_coords, max_zoom=16)
    return mc


def map_geocode_route(
    requested_waypoints :list[str],
    routing_base_url : str,
    routing_profile : str,
    routing_engine : str,
    routing_options : dict,

    color : str,
    weight : str,
    tiles:str, 
    attribution:str,

    geocoding_base_url : str,
    geocoding_user_agent : str,
    geocoding_timeout : int = 30,
    geocoding_interval : float = 1.0,

):
    routing_options = routing_options.copy()
    routing_options["geojson"] = True

    route = geocode_route(requested_waypoints,routing_base_url, routing_profile, routing_engine, routing_options, geocoding_base_url,geocoding_user_agent,geocoding_timeout = geocoding_timeout, geocoding_interval=geocoding_interval)
    if "trips" in route:
        coordinates = route["trips"][0]["geometry"]["coordinates"]
        return draw(coordinates,color,weight,tiles,attribution)
    else:
        coordinates = route["routes"][0]["geometry"]["coordinates"]
        return draw(coordinates,color,weight,tiles,attribution)

def map_isochrones(base_url : str, coords : tuple, profile : str, minutes : list[int], tiles:str, attribution:str):
    
    result = isochrones(base_url,coords,profile,minutes)

    mc = folium.Map(
        tiles = tiles,
        attr = attribution,
        control_scale = True
    )
    markercoords = _to_folium([coords])[0]
    folium.Marker(markercoords).add_to(mc)
    layer = folium.GeoJson(
    result,
    style_function=lambda feature: {
        "color": feature["properties"]["color"],
        "weight": 3,
        "opacity": 0.9,
        "fill": True,
        "fillColor": feature["properties"]["color"],
        "fillOpacity": 0.2
    },
    tooltip=folium.GeoJsonTooltip(
        fields=["contour"],
        aliases=["Minutes"]
    )
    ).add_to(mc)

    mc.fit_bounds(layer.get_bounds())
    return mc

def map_geocode_isochrones(
            valhalla_base_url : str, 
            location : str, 
            valhalla_profile : str, 
            minutes : list[int], 
            tiles:str, 
            attribution:str,
            
            nominatim_base_url : str,
            user_agent : str,
            nominatim_timeout : int = 30,
            ):

    geocoding_result = geocode(nominatim_base_url,location,user_agent,True,nominatim_timeout)
    return map_isochrones(valhalla_base_url,geocoding_result,valhalla_profile,minutes,tiles,attribution)
    