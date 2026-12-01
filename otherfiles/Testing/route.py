import os
from types import SimpleNamespace
from unittest.mock import patch
from cartons import route

base_url = "https://router.project-osrm.org"

coords = [
    (13.388860, 52.517037),
    (13.397634, 52.529407)
]

waypoints = [
    coords[0],
    (13.393, 52.523),
    coords[1]
]

with patch("cartons.routing.OSRM") as osrm:
    for points in (coords, waypoints):
        result = SimpleNamespace(
            geometry=[list(p) for p in points],
            distance=1500,
            duration=300
        )

        osrm.return_value.directions.return_value = result

        assert route(base_url, points, "driving") is result

        osrm.assert_called_with(base_url=base_url)

        osrm.return_value.directions.assert_called_with(
            overview="full",
            profile="driving",
            locations=points
        )

    osrm.return_value.directions.reset_mock()

    for invalid in (
        [(7, 47)],
        [(7, 91), (8, 48)],
        [(True, 47), (8, 48)]
    ):
        try:
            route(base_url, invalid, "driving")
        except ValueError:
            pass
        else:
            raise AssertionError(
                f"Invalid coordinates accepted: {invalid!r}"
            )

    osrm.return_value.directions.assert_not_called()

print("Routing arguments and validation OK")

# Live OSRM test
if os.environ.get("CARTONS_SKIP_LIVE") != "1":
    for points in (coords, waypoints):
        result = route(base_url, points, "driving")

        assert result.distance > 0
        assert result.duration > 0
        assert len(result.geometry) >= 2

        assert all(
            -180 <= lon <= 180 and -90 <= lat <= 90
            for lon, lat in result.geometry
        )

    print("Live OSRM routing OK")