
# cartons

[AI-readable project overview](./llms.txt)

[![PyPI](https://img.shields.io/pypi/v/cartons)](https://pypi.org/project/cartons/)
[![Python](https://img.shields.io/pypi/pyversions/cartons)](https://pypi.org/project/cartons/)
[![License](https://img.shields.io/github/license/AndPan3/cartons)](./LICENSE)
[![CI](https://github.com/AndPan3/cartons/actions/workflows/tests.yml/badge.svg)](https://github.com/AndPan3/cartons/actions/workflows/tests.yml)

![cartons logo](./otherfiles/brand/logo-full.png)

**For the full documentation, visit [the cartons documentation](./otherfiles/documentation.md).**

## What is cartons?

cartons is an independent, open-source Swiss Python library
that combines routing, interactive map visualisation and
basic geometry operations into one simple toolkit.

It builds on routingpy, Folium and Shapely.

## Install

Python 3.10 or newer is required.

```bash
pip install cartons
```

## Quick guide

Create an interactive route map from Bern to Zürich:

```python
import cartons

coords = [
    [7.4442153, 46.94686],
    [8.5431302, 47.3668725]
]

m = cartons.quick_map(
    "https://router.project-osrm.org",
    coords,
    "driving"
)

m.save("route.html")
```

### What can you do with cartons?

| Function | Purpose |
|---|---|
| `route()` | Calculate a route |
| `quick_map()` | Quickly create a route map |
| `map_route()` | Create a custom route map |
| `draw()` | Visualise existing coordinates |
| `line_string_route()` | Convert a route to a Shapely LineString |
| `geo_json_geometry()` | Convert a route to GeoJSON |

## Important links

- [Documentation](./otherfiles/documentation.md)
- [PyPI](https://pypi.org/project/cartons/)
- [GitHub](https://github.com/AndPan3/cartons)
- [AI-readable overview](./llms.txt)
- [Branding](./otherfiles/brand/branding.md)
- [Roadmap](./roadmap.md)
- [Licence — MIT](./LICENSE)

## Important information

- Coordinates are provided in `[longitude, latitude]` order.
- Routing functions require a functioning OSRM server.
- cartons is licensed under the MIT licence.
- cartons is always written with a lowercase "c".
- The official mascot of cartons is a mallard
  (Anas platyrhynchos).

Made in Switzerland.

Have a wonderful day!
