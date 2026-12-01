from cartons import route
from cartons import map_route
from cartons import draw
from cartons import quick_map
from cartons import line_string_route
from cartons import geo_json_geometry
import cartons

from cartons import (
    route,
    map_route,
    draw,
    quick_map,
    line_string_route,
    geo_json_geometry
)

for function in (
    route,
    map_route,
    draw,
    quick_map,
    line_string_route,
    geo_json_geometry
):
    assert callable(function)
    assert getattr(cartons, function.__name__) is function

print("Public imports OK")