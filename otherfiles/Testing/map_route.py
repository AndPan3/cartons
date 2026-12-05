
from types import SimpleNamespace
from unittest.mock import patch
import folium
from cartons import map_route

base_url = "https://router.project-osrm.org"

coords = [
    (13.388860, 52.517037),
    (13.393, 52.523),
    (13.397634, 52.529407)
]

geometry = [
    list(coords[0]),
    [13.39, 52.519],
    list(coords[1]),
    [13.396, 52.527],
    list(coords[2])
]

expected = [[lat, lon] for lon, lat in geometry]

with patch("cartons.routing.OSRM") as osrm:
    osrm.return_value.directions.return_value = SimpleNamespace(
        geometry=geometry
    )

    for marker in (True, False):
        m = map_route(
            base_url,
            coords,
            osrm_profile="driving",
            color="red",
            weight=5,
            tiles="OpenStreetMap",
            attribution="OpenStreetMap contributors",
            marker=marker
        )

        assert isinstance(m, folium.Map)

        markers = [
            c for c in m._children.values()
            if isinstance(c, folium.Marker)
        ]

        assert [c.location for c in markers] == (
            [[lat, lon] for lon, lat in coords]
            if marker else []
        )

        line = next(
            c for c in m._children.values()
            if isinstance(c, folium.PolyLine)
        )

        assert line.locations == expected
        assert line.options["color"] == "red"
        assert line.options["weight"] == 5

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
        map_route(
            base_url,
            [(7, 91), (8, 48)],
            "driving",
            "red",
            5,
            "OpenStreetMap",
            "OpenStreetMap contributors"
        )
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid coordinates accepted")

    osrm.return_value.directions.assert_not_called()

print("Route maps, waypoint markers, styling, bounds and validation OK")