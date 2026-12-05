
import json
from types import SimpleNamespace
from unittest.mock import patch
from shapely import LineString
from cartons import line_string_route, geo_json_geometry

base_url = "https://router.project-osrm.org"

coords = [
    (13.388860, 52.517037),
    (13.397634, 52.529407)
]

geometry = [
    list(coords[0]),
    [13.39, 52.52],
    list(coords[1])
]

with patch("cartons.routing.OSRM") as osrm:
    osrm.return_value.directions.return_value = SimpleNamespace(
        geometry=geometry
    )

    line = line_string_route(base_url, coords, "driving")

    assert isinstance(line, LineString)
    assert [list(p) for p in line.coords] == geometry
    assert line.length > 0

    raw = geo_json_geometry(base_url, coords, "driving")

    assert isinstance(raw, str)

    parsed = json.loads(raw)

    assert parsed["type"] == "LineString"
    assert parsed["coordinates"] == geometry

    osrm.return_value.directions.assert_called_with(
        overview="full",
        profile="driving",
        locations=coords
    )

    osrm.return_value.directions.reset_mock()

    for function in (line_string_route, geo_json_geometry):
        try:
            function(base_url, [(7, 47)], "driving")
        except ValueError:
            pass
        else:
            raise AssertionError(
                f"{function.__name__} accepted invalid coordinates"
            )

    osrm.return_value.directions.assert_not_called()

print("Shapely, GeoJSON, longitude-first geometry and validation OK")