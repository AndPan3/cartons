# cartons

[![PyPI](https://img.shields.io/pypi/v/cartons)](https://pypi.org/project/cartons/)
[![Python](https://img.shields.io/pypi/pyversions/cartons)](https://pypi.org/project/cartons/)
[![License](https://img.shields.io/github/license/AndPan3/cartons)](https://github.com/AndPan3/cartons/blob/main/LICENSE)
[![CI](https://github.com/AndPan3/cartons/actions/workflows/tests.yml/badge.svg)](https://github.com/AndPan3/cartons/actions/workflows/tests.yml)

<p align="center">
  <img src="https://raw.githubusercontent.com/AndPan3/cartons/main/otherfiles/brand/logo-full.png" width="60%" alt="cartons logo">
</p>

**GIS, but yours and truthfully simple.**

cartons is a Swiss Python library for routing with OSRM and Valhalla, drawing interactive Folium maps and working with route geometry in Shapely and GeoJSON.

[Documentation](otherfiles/documentation.md) · [Migration guide](otherfiles/documentation.md#migrating-from-20x) · [Roadmap](roadmap.md) · [PyPI](https://pypi.org/project/cartons/)

> [!IMPORTANT]
> This README and [documentation.md](otherfiles/documentation.md) describe an unreleased version of cartons. For cartons 2.0.3 (including 2.0.3.post1), please visit [PyPI](https://pypi.org/project/cartons/2.0.3.post1/) or the archived [README](https://github.com/AndPan3/cartons/blob/65f5f0d1f0a668032bf7522a70aad69eda2a2a46/README.md) and [documentation](https://github.com/AndPan3/cartons/blob/65f5f0d1f0a668032bf7522a70aad69eda2a2a46/otherfiles/documentation.md).

## Get started

Use Python 3.10 or newer. From the repository root, run

```bash
python -m pip install -e .
```

For the published release, use `python -m pip install cartons` instead.

### Draw a map without a routing server

Every function takes **(longitude, latitude)** pairs. Here are Bern and Zürich.

```python
import cartons

coords = [(7.4442, 46.9469), (8.5417, 47.3769)]
m = cartons.draw(coords)
m.save("straight-line.html")
```

Open the HTML file in a browser. You'll see a straight line between the two cities. The duck can fly that way. Your car probably can't.

### Follow the roads

Use `quick_map()` with a routing server that covers your coordinates. Replace the example server address with yours. Map tiles and browser assets may still require an internet connection.

```python
import cartons

coords = [(7.4442, 46.9469), (8.5417, 47.3769)]
m = cartons.quick_map("http://localhost:5000", coords, "driving")
m.save("road-route.html")
```

For Valhalla, change the server, profile and engine together.

```python
import cartons

coords = [(7.4442, 46.9469), (8.5417, 47.3769)]
m = cartons.quick_map("http://localhost:8002", coords, "auto", engine="valhalla")
m.save("valhalla.html")
```

## Choose a function

| I want to… | Use | Returns |
|---|---|---|
| Calculate distance, duration and geometry | `route()` | Server response as a dictionary |
| Optimise the order of stops | `route(..., trip=True)` | Engine-specific trip response |
| See a route immediately | `quick_map()` | Folium map |
| Choose markers, line style and tiles | `map_route()` | Folium map |
| Connect points in the supplied order | `draw()` | Folium map |
| Work with a route in Shapely | `line_string_route()` | Shapely `LineString` |
| Save a route geometry as JSON | `geo_json_geometry()` | GeoJSON string |

OSRM is the default. Valhalla also supports `costing_options` on routing and geometry calls. For optimised trips, OSRM returns to the start by default and Valhalla keeps the supplied endpoints. See [trip examples](otherfiles/documentation.md#optimise-waypoint-order) and the [response guide](otherfiles/documentation.md#read-the-response).

## Project

- [Run the offline tests](otherfiles/documentation.md#testing-and-development)
- [Map tiles and attribution](otherfiles/documentation.md#map-tiles-and-attribution)
- [Branding and artwork credits](otherfiles/brand/branding.md) · [MIT licence](LICENSE)
- [AI-readable overview](llms.txt) · [Full LLM notes](otherfiles/more-information/full-llms.txt)

Made in Switzerland. The mallard is intentional.

<img src="https://raw.githubusercontent.com/AndPan3/cartons/main/otherfiles/brand/favicon.svg" width="64" alt="cartons brand symbol">
