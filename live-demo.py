import cartons as meow

valhalla_url = "http://server.local:8002"
nominatim_url =  "http://server.local:8003"
tiles = "https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp"
attr = "© MIERUNE"

routemap = meow.map_geocode_route(["Zofingen","Olten"],valhalla_url,"auto","valhalla",{},"#FF0000",5,tiles=tiles, attribution=attr, geocoding_base_url=nominatim_url,    geocoding_user_agent="cartons is cool", geocoding_timeout=30,geocoding_interval=0, tooltip=True)

marker1 = meow.geocode(nominatim_url,"Olten Mcdonald's","cartonsiscool",parse=True,timeout=30)
marker2 = meow.geocode(nominatim_url,"Coop Olten", "cartonsiscool", parse = True, timeout= 30)
coords = [marker1 , marker2]
markermap = meow.markers(coords,tooltip=["yum","buy"],tiles=tiles,attr=attr)

isochrone = meow.map_geocode_isochrones(valhalla_url,"Olten","pedestrian",[1,5,10,120],tiles=tiles,attribution=attr,nominatim_base_url=nominatim_url,user_agent="cartonsiscool",nominatim_timeout=30)

maps = [routemap,markermap,isochrone]
beautiful_map= meow.merge(maps)

beautiful_map.save("map.html")
