from .http import route
import folium
import copy
import time
from .helpers import Coordinates, _to_folium, _markers, _check_coords
from .http import geocode, geocode_route, geocode_isochrones, isochrones
from .osm import osm_geojson
# questions? check our reddit community out at https://www.reddit.com/r/cartonspython/

def map_route(
        base_url, 
        coords: Coordinates, 
        osrm_profile: str,
        color:str, weight:int,
        tiles:str,attribution:str,
        engine = "osrm",
        marker: bool= True,
        tooltip : str = ""):

    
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
    
    if tooltip == "":
        tooltip = None

    folium.PolyLine(
        foliumcoords,
        color=color,
        weight=weight,
        tooltip=tooltip
    ).add_to(m)
    m.fit_bounds(foliumcoords)
    return m

def draw(
        coords: Coordinates, 
        color="blue", 
        weight=5,
        tiles="https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp",
        attribution="© MIERUNE",
        tooltip : str = ""):

    _check_coords(coords)
    foliumcoords = _to_folium(coords) 
    mc = folium.Map(
        zoom_start=2,
        tiles=tiles,
        attr=attribution,
        control_scale=True,
    )

    if tooltip == "":
        tooltip = None

    folium.PolyLine(
        foliumcoords,
        color=color,
        weight=weight,
        tooltip=tooltip
    ).add_to(mc)
    mc.fit_bounds(foliumcoords)

    return mc

def quick_map(
        base_url,
        coords: Coordinates,
        osrm_profile: str,
        engine = "osrm",
        tooltip : str = ""
):
    getroute=route(base_url,
                    coords,
                    osrm_profile,
                    engine,
                    {"geojson" : True})

    routecoords = getroute["routes"][0]["geometry"]["coordinates"]
    foliumcoords = _to_folium(routecoords)

    if tooltip == "":
        tooltip = None

    sm = folium.Map(
        tiles="https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp",
        attr="Copyright: © MIERUNE",
        control_scale=True,

    )

    folium.PolyLine(
        foliumcoords,
        color="red",
        weight=5,
        tooltip = tooltip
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

    for coord, location in zip(geocoded_coords, locations):
        folium.Marker(coord, tooltip=location).add_to(mc)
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

    tooltip : bool = True

):
    routing_options = routing_options.copy()
    routing_options["geojson"] = True

    if tooltip:
        tooltip = " → ".join(requested_waypoints)
    else:
        tooltip = ""
    route = geocode_route(requested_waypoints,routing_base_url, routing_profile, routing_engine, routing_options, geocoding_base_url,geocoding_user_agent,geocoding_timeout = geocoding_timeout, geocoding_interval=geocoding_interval)
    if "trips" in route:
        coordinates = route["trips"][0]["geometry"]["coordinates"]
        return draw(coordinates,color,weight,tiles,attribution,tooltip)
    else:
        coordinates = route["routes"][0]["geometry"]["coordinates"]
        return draw(coordinates,color,weight,tiles,attribution,tooltip)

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
def duck(bow : bool = False):
    if bow == False:
        print(f"      __")
        print(f"    <(o )___")
        print(f"   (  ._>   )")
        print(f"  ~^~^~^~^~^~^~")
    elif bow == True:
        print(f"      ><")
        print(f"    <(o )___")
        print(f"   (  ._>   )")
        print(f"  ~^~^~^~^~^~^~")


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

def merge(
    maps: list,
    tiles="https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp",
    attr="Copyright: © MIERUNE"
):
    map = folium.Map(
        tiles= tiles,
        attr = attr
    )
    for m in maps:
        for child in m._children.values():
            if isinstance(child, (folium.TileLayer, folium.FitBounds, folium.LayerControl)):
                continue
            copied = copy.deepcopy(child)
            copied.add_to(map)

    if map.get_bounds() == [[None,None],[None,None]]:
        raise ValueError("cartons: Map is empty")
    else:
        map.fit_bounds(map.get_bounds())
    return map

def markers(
    coords : list,
    tooltip : list,
    tiles="https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp",
    attr="Copyright: © MIERUNE"
):
    if tooltip and len(tooltip) != len(coords):
        raise ValueError("Cartons: Tooltip and coordinate counts must match.")
    
    if len(coords) == 1:
        _check_coords(coords, y=False)
    else:
        _check_coords(coords)
    coords = _to_folium(coords)
    m = folium.Map(
        tiles=tiles,
        attr = attr
    )
    if tooltip != []:
        for coord, name in zip(coords, tooltip):
            folium.Marker(
                location = coord,
                tooltip = name
            ).add_to(m)
    else:
        for coord in coords:
            folium.Marker(
                location = coord,
            ).add_to(m)
    m.fit_bounds(coords, max_zoom=16)
    return m

def map_osm(
    data : dict,
    name : str = "OSM Features",
    tiles : str ="https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp",
    attr : str ="Copyright: © MIERUNE",
    tooltip : bool = False
            ):
    geojson = osm_geojson(data)
    address = []
    if tooltip:
        for feature in geojson["features"]:
            properties = feature.get("properties")
            tags = properties.get("tags", {})
            name1 = tags.get("name", "")
            amenity = tags.get("amenity", "")
            street = tags.get("addr:street","")
            housenumber = tags.get("addr:housenumber","")
            postcode = tags.get("addr:postcode","")
            city = tags.get("addr:city","")
            for thing in (street, housenumber, postcode, city):
                thing.strip()
            properties["name"] = name1
            properties["amenity"] = amenity
            properties["address"] = f"{street} {housenumber}, {postcode} {city}"
            if not any([street, housenumber, postcode, city]):
                properties["address"] = "Unknown address"
                continue
            if  not any ([street, housenumber]):
                properties["address"] = f"{postcode} {city}"
                continue
            if not street:
                properties["address"] = f"No street found | {postcode} {city}"
                continue           
            if not any([city, postcode]):
                properties["address"] = f"{street} {housenumber}"
                continue
    if not geojson["features"]:
        raise ValueError("cartons: geojson is empty")

    m = folium.Map(
        tiles=tiles,
        attr = attr,
    )

    layer = folium.GeoJson(geojson,name=name)
    if tooltip == True:
        tooltip = folium.GeoJsonTooltip(fields=["name", "amenity", "address"])
        tooltip.add_to(layer)

    layer.add_to(m)
    bounds = m.get_bounds()
    m.fit_bounds(bounds)
    return m