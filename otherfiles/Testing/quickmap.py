from types import SimpleNamespace
from unittest.mock import patch
import folium
from cartons import quick_map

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

expected = [[lat, lon] for lon, lat in geometry]

with patch("cartons.routing.OSRM") as osrm:
    osrm.return_value.directions.return_value = SimpleNamespace(
        geometry=geometry
    )

    m = quick_map(base_url, coords, "driving")

    assert isinstance(m, folium.Map)

    line = next(
        c for c in m._children.values()
        if isinstance(c, folium.PolyLine)
    )

    assert line.locations == expected
    assert line.options["color"] == "red"
    assert line.options["weight"] == 5

    assert any(
        isinstance(c, folium.TileLayer)
        and "tile.mierune.co.jp" in c.tiles
        for c in m._children.values()
    )

    bounds = next(
        c for c in m._children.values()
        if isinstance(c, folium.FitBounds)
    )

    assert bounds.bounds == expected
    assert "L.polyline" in m.get_root().render()

    osrm.return_value.directions.assert_called_with(
        overview="full",
        profile="driving",
        locations=coords
    )

    osrm.return_value.directions.reset_mock()

    try:
        quick_map(
            base_url,
            [(181, 47), (8, 48)],
            "driving"
        )
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid coordinates accepted")

    osrm.return_value.directions.assert_not_called()

print("Quick map, geometry conversion, MIERUNE and validation OK")