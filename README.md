
# cartons

> [!WARNING]
> This branch is currently under active development and may not work.
> For the stable version, please use the [main branch](https://github.com/AndPan3/cartons/tree/main).

And also: All routing functions on this branch are currently broken.

[AI-readable project overview](https://github.com/AndPan3/cartons/blob/main/llms.txt)

[![PyPI](https://img.shields.io/pypi/v/cartons)](https://pypi.org/project/cartons/)
[![Python](https://img.shields.io/pypi/pyversions/cartons)](https://pypi.org/project/cartons/)
[![License](https://img.shields.io/github/license/AndPan3/cartons)](https://github.com/AndPan3/cartons/blob/main/LICENSE)
[![CI](https://github.com/AndPan3/cartons/actions/workflows/tests.yml/badge.svg)](https://github.com/AndPan3/cartons/actions/workflows/tests.yml)

<p align="center">
  <img src="https://raw.githubusercontent.com/AndPan3/cartons/main/otherfiles/brand/logo-full.png" width="60%" alt="cartons logo">
</p>

**For the full documentation, visit [the cartons documentation](https://github.com/AndPan3/cartons/blob/main/otherfiles/documentation.md).**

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

- [Documentation](https://github.com/AndPan3/cartons/blob/main/otherfiles/documentation.md)
- [PyPI](https://pypi.org/project/cartons/)
- [GitHub](https://github.com/AndPan3/cartons)
- [AI-readable overview](https://raw.githubusercontent.com/AndPan3/cartons/main/llms.txt)
- [Full LLM documentation](https://raw.githubusercontent.com/AndPan3/cartons/main/otherfiles/more-information/full-llms.txt)
- [Branding](https://github.com/AndPan3/cartons/blob/main/otherfiles/brand/branding.md)
- [Brand assets](https://github.com/AndPan3/cartons/tree/main/otherfiles/brand)
- [Roadmap](https://github.com/AndPan3/cartons/blob/main/roadmap.md)
- [Licence — MIT](https://github.com/AndPan3/cartons/blob/main/LICENSE)

## Important information

- Coordinates are provided in `[longitude, latitude]` order.
- Routing functions require a functioning OSRM server.
- cartons is licensed under the MIT licence.
- cartons is always written with a lowercase "c".
- The official mascot of cartons is a mallard
  (Anas platyrhynchos).
- The official logos and wordmarks are in the public domain.

Made in Switzerland.

Have a wonderful day!

<img src="https://raw.githubusercontent.com/AndPan3/cartons/main/otherfiles/brand/favicon.svg" width="64" alt="cartons brand symbol">
