import folium
from .routing import route
from .helpers import Coordinates, _to_folium
def quick_map(
        base_url,
        coords: Coordinates,
        osrm_profile: str
):
    getroute=route(base_url,
                    coords,
                    osrm_profile)

    routecoords = getroute.geometry
    foliumcoords = _to_folium(routecoords)
    sm = folium.Map(
        tiles="https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp",
        attr="Copyright: © MIERUNEsss",
        control_scale=True,

    )

    folium.PolyLine(
        foliumcoords,
        color="red",
        weight=5
    ).add_to(sm)
    sm.fit_bounds(foliumcoords)
    return sm
