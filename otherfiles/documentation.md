# cartons

[AI-readable project overview](https://github.com/AndPan3/cartons/blob/main/llms.txt) · [Raw llms.txt](https://raw.githubusercontent.com/AndPan3/cartons/main/llms.txt)

[![PyPI version](https://img.shields.io/pypi/v/cartons?label=PyPI&logo=pypi&logoColor=white)](https://pypi.org/project/cartons/)
[![Python versions](https://img.shields.io/pypi/pyversions/cartons?logo=python&logoColor=white)](https://pypi.org/project/cartons/)
[![License](https://img.shields.io/github/license/AndPan3/cartons)](https://github.com/AndPan3/cartons/blob/main/LICENSE)
[![Cartons CI](https://github.com/AndPan3/cartons/actions/workflows/tests.yml/badge.svg)](https://github.com/AndPan3/cartons/actions/workflows/tests.yml)
[![PyPI Upload](https://img.shields.io/github/actions/workflow/status/AndPan3/cartons/python-publish.yml?label=PyPI%20Upload&logo=pypi)](https://github.com/AndPan3/cartons/actions/workflows/python-publish.yml)

<p align="center">
  <img src="https://raw.githubusercontent.com/AndPan3/cartons/main/otherfiles/brand/logo-full.png" alt="cartons logo" width="40%">
</p>


A lightweight, open-source Swiss Python toolkit for **OSRM routing, route geometry conversion, and interactive Folium maps**.

cartons provides a small API for going from coordinates to routes, maps, Shapely geometry, and GeoJSON without having to wire together OSRM, routingpy, Folium, and Shapely yourself.

```text
coordinates
    │
    ├── route() ──────────────> OSRM route
    │
    ├── map_route() ──────────> configurable Folium map
    │
    ├── quick_map() ──────────> quick Folium map
    │
    ├── draw() ───────────────> existing path on a Folium map
    │
    ├── line_string_route() ──> Shapely LineString
    │
    └── geo_json_geometry() ──> GeoJSON geometry string
```

**Documented release:** 2.0.2 (December 8, 2026). This documentation describes the 2.0.2 API. See [PyPI](https://pypi.org/project/cartons/) for the latest published release and the [README](../README.md) for a quick introduction. The README displayed on PyPI is a snapshot taken when the package was published; use this [GitHub documentation](https://github.com/AndPan3/cartons/blob/main/otherfiles/documentation.md) for documentation corrections.

## Preview

Existing route previews; map styles may differ from the current defaults.

### Geneva → Zürich

![Geneva to Zürich route](https://raw.githubusercontent.com/AndPan3/cartons/main/img/img1.png)

### Bern → Zürich

![Bern to Zürich route](https://raw.githubusercontent.com/AndPan3/cartons/main/img/img2.png)

### Route detail

![Zoomed route detail in Luzern](https://raw.githubusercontent.com/AndPan3/cartons/main/img/img3.png)

## Installation

cartons requires **Python 3.10 or newer**.

```bash
python -m pip install cartons
```

To install the latest repository version instead:

```bash
python -m pip install "git+https://github.com/AndPan3/cartons.git"
```

## Quick start

```python
import cartons

coords = [
    [7.4442153, 46.94686],    # Bern
    [8.5431302, 47.3668725],  # Zürich
]

result = cartons.route(
    "https://router.project-osrm.org",
    coords,
    "driving",
)

print(result.distance)  # metres
print(result.duration)  # seconds
```

All cartons coordinates are supplied as:

```text
[longitude, latitude]
```

cartons requires at least two coordinate pairs. See [Coordinate order](#coordinate-order) and [Errors](#errors) for details.

## Quick map

If you just want to route some coordinates and display the result:

```python
import cartons

coords = [
    [7.4442153, 46.94686],
    [8.5431302, 47.3668725],
]

m = cartons.quick_map(
    "https://router.project-osrm.org",
    coords,
    "driving",
)

m.save("route.html")
```

`quick_map()` uses MIERUNE tiles, a red route line with a weight of 5, and automatically fits the map around the returned route.

## Configurable route map

Use `map_route()` when you want control over the map appearance:

```python
import cartons

coords = [
    [7.4442153, 46.94686],
    [8.5431302, 47.3668725],
]

m = cartons.map_route(
    "https://router.project-osrm.org",
    coords,
    osrm_profile="driving",
    color="red",
    weight=5,
    tiles="OpenStreetMap",
    attribution="© OpenStreetMap contributors",
    marker=True,
)

m.save("route.html")
```

`map_route()`:

- requests a route from OSRM
- converts the returned `[lon, lat]` geometry to Folium's `[lat, lon]` order
- draws the route as a `PolyLine`
- optionally adds a marker at every original input waypoint, including intermediate waypoints
- automatically fits the map around the route
- returns a `folium.Map`

## Draw existing coordinates

`draw()` does **not** calculate a route.

Use it when you already have coordinates that you want to display:

```python
import cartons

coords = [
    [7.4442153, 46.94686],
    [8.5431302, 47.3668725],
]

m = cartons.draw(coords)

m.save("line.html")
```

Like the routing functions, `draw()` expects `[longitude, latitude]` coordinates and converts them to Folium’s coordinate order internally. MIERUNE is the default tile provider.

You can customize the map:

```python
m = cartons.draw(
    coords,
    color="purple",
    weight=7,
    tiles="OpenStreetMap",
    attribution="© OpenStreetMap contributors",
)
```

## Coordinate order

Since version 1.5.0, all six public cartons functions use the same coordinate convention.

### Coordinate types

The following aliases are defined in [`cartons/helpers.py`](https://github.com/AndPan3/cartons/blob/main/cartons/helpers.py):

```python
from collections.abc import Sequence

Coordinate = Sequence[float]
Coordinates = Sequence[Coordinate]
```

Each pair must contain exactly two numeric values in longitude/latitude order. Lists and tuples are supported. The runtime validator accepts integers and floats, excluding booleans.

### Routing

Functions that send coordinates to OSRM use:

```text
[longitude, latitude]
```

This applies to `route()`, `map_route()`, `quick_map()`, `line_string_route()` and `geo_json_geometry()`.

Example:

```python
coords = [
    [7.4442153, 46.94686],
    [8.5431302, 47.3668725],
]
```

### Direct drawing

`cartons.draw()` also accepts:

```text
[longitude, latitude]
```

Example:

```python
coords = [
    [7.4442153, 46.94686],
    [8.5431302, 47.3668725],
]
```

`map_route()`, `quick_map()` and `draw()` handle the conversion to Folium’s `[latitude, longitude]` coordinate order internally.

> **Upgrading to 1.5.0:** Older versions of `draw()` accepted `[latitude, longitude]`. Reverse those input pairs when upgrading. The routing functions retain their existing coordinate order.
>
> **Upgrading to 2.0.0:** Coordinate pairs remain `[longitude, latitude]`. The positional argument order changed for `map_route()`, `line_string_route()` and `geo_json_geometry()`. All five routing functions now start with `base_url, coords, osrm_profile`.

| Function | Before 2.0.0 | Since 2.0.0 |
|---|---|---|
| `map_route()` | `base_url, coords, color, weight, tiles, attribution, osrm_profile, marker=True` | `base_url, coords, osrm_profile, color, weight, tiles, attribution, marker=True` |
| `line_string_route()` | `coords, osrm_profile, base_url` | `base_url, coords, osrm_profile` |
| `geo_json_geometry()` | `coords, osrm_profile, base_url` | `base_url, coords, osrm_profile` |

Using keyword arguments for `base_url`, `coords` and `osrm_profile` makes the argument order explicit.

## Public API

cartons currently exposes six functions from the package root:

| Function | Purpose | Returns |
|---|---|---|
| `route()` | Calculate an OSRM route | routingpy route result |
| `map_route()` | Calculate and draw a configurable route | `folium.Map` |
| `quick_map()` | Calculate and quickly draw a route | `folium.Map` |
| `draw()` | Draw existing coordinates without routing | `folium.Map` |
| `line_string_route()` | Calculate a route and convert its geometry | `shapely.LineString` |
| `geo_json_geometry()` | Calculate a route and convert its geometry to GeoJSON | `str` |

All six can be imported directly:

```python
from cartons import (
    route,
    map_route,
    quick_map,
    draw,
    line_string_route,
    geo_json_geometry,
)
```

## `route()`

```python
route(base_url, coords, osrm_profile)
```

Calculates a route using an OSRM-compatible server.

```python
result = cartons.route(
    "https://router.project-osrm.org",
    [
        [6.143158, 46.204391],
        [8.541694, 47.376887],
    ],
    "driving",
)
```

cartons requests the full route overview from routingpy/OSRM.

The returned routingpy object can provide data such as:

```python
result.geometry  # route coordinates in [longitude, latitude] order
result.distance  # metres
result.duration  # seconds
```

The geometry uses `[longitude, latitude]` order.

### Multiple waypoints

More than two coordinates can be supplied:

```python
coords = [
    [6.143158, 46.204391],  # Geneva
    [7.447447, 46.948271],  # Bern
    [8.541694, 47.376887],  # Zürich
]

result = cartons.route(
    "https://router.project-osrm.org",
    coords,
    "driving",
)
```

Coordinates are visited in the order supplied.

## `map_route()`

```python
map_route(
    base_url,
    coords,
    osrm_profile,
    color,
    weight,
    tiles,
    attribution,
    marker=True,
)
```

Calculates a route and displays it on a configurable Folium map.

| Parameter | Description |
|---|---|
| `base_url` | OSRM server URL |
| `coords` | Routing coordinates in `[lon, lat]` order |
| `osrm_profile` | Profile passed to OSRM |
| `color` | Route line color |
| `weight` | Route line width |
| `tiles` | Folium tile provider or tile URL |
| `attribution` | Attribution for the tile source |
| `marker` | Whether to add markers at all original input waypoints; defaults to `True` |

Returns a `folium.Map`.

## `quick_map()`

```python
quick_map(base_url, coords, osrm_profile)
```

A simpler route-to-map helper.

It calculates the route, creates a Folium map, draws the route, fits the map around it, and returns the resulting `folium.Map`.

The default style uses MIERUNE tiles with a red line and a weight of 5. `quick_map()` does not add waypoint markers.

Use `map_route()` instead when you need custom styling or waypoint markers.

## `draw()`

```python
draw(
    coords,
    color="blue",
    weight=5,
    tiles="https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp",
    attribution="© MIERUNE",
)
```

Draws an existing path without contacting OSRM.

`coords` must be in `[longitude, latitude]` order. cartons handles the conversion to Folium internally.

Returns a `folium.Map`.

## `line_string_route()`

```python
line_string_route(base_url, coords, osrm_profile)
```

Calculates an OSRM route and converts the returned geometry to a Shapely `LineString`.

```python
line = cartons.line_string_route(
    "https://router.project-osrm.org",
    [
        [7.4442153, 46.94686],
        [8.5431302, 47.3668725],
    ],
    "driving",
)

print(line)
```

The coordinates remain geographic longitude/latitude coordinates.

> `LineString.length` is a planar length in coordinate units (degrees), not road distance in metres or kilometres. Use the routing result's distance when you need routed distance.

## `geo_json_geometry()`

```python
geo_json_geometry(base_url, coords, osrm_profile)
```

Calculates a route, converts it to a Shapely `LineString`, and serializes that geometry as GeoJSON.

```python
geojson = cartons.geo_json_geometry(
    "https://router.project-osrm.org",
    [
        [7.4442153, 46.94686],
        [8.5431302, 47.3668725],
    ],
    "driving",
)

print(geojson)
```

The return value is a **GeoJSON geometry string**, not a complete GeoJSON `Feature` or `FeatureCollection`.

## OSRM servers

cartons is a client library. It does **not** contain its own routing engine.

You provide an OSRM-compatible server:

```python
base_url = "https://router.project-osrm.org"
```

The public OSRM demo server is useful for development and experimentation. Applications with production requirements should use an appropriate routing service or their own OSRM deployment.

The meaning and availability of routing profiles depend on the configured OSRM server.

## Map tiles and attribution

Folium maps load map tiles from the configured tile provider.

`draw()` and `quick_map()` use MIERUNE raster tiles by default:

```text
https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp
```

`map_route()` requires a tile provider or tile URL and attribution. `draw()` also accepts custom tiles and attribution. For example, `tiles="OpenStreetMap"` with `attribution="© OpenStreetMap contributors"`.

Check the current [MIERUNE tile documentation](https://mierune.github.io/tiles/) and any underlying data attribution requirements before deploying a map. The provider documentation displays credits to MIERUNE, OpenMapTiles and OpenStreetMap contributors. The built-in attribution strings (`© MIERUNE` in `draw()` and `Copyright: © MIERUNE` in `quick_map()`) do not include all of those credits. Review the provider requirements before publishing maps. Use custom tiles and attribution with `draw()` or `map_route()` when needed.

When choosing custom tiles, make sure you follow the provider's usage and attribution requirements.

cartons does not host or proxy map tiles.

### Offline use

Routing can work without an internet connection if a reachable local OSRM server is available. `draw()` requires no routing server. To display maps completely offline, ensure the map tiles and any JavaScript, CSS or other assets required by the generated Folium HTML are available locally.

## Geometry

OSRM route geometry is represented as:

```text
[longitude, latitude]
```

`line_string_route()` preserves that order when constructing the Shapely geometry, and `geo_json_geometry()` preserves it when serializing to GeoJSON.

For Folium maps, cartons internally converts route geometry or original input coordinates to:

```text
[latitude, longitude]
```

because that is the order expected by Folium/Leaflet.

## Errors

All six public functions validate coordinates through `route()` or `draw()`.

Input requirements:

- At least two coordinate pairs.
- Exactly two values per pair, in `[longitude, latitude]` order.
- Values must be integers or floats, excluding booleans.
- Longitude must be between −180 and 180 degrees, inclusive.
- Latitude must be between −90 and 90 degrees, inclusive.
- `NaN` and infinity are not accepted.

Invalid numeric types, values and insufficient coordinate counts raise `ValueError`. Malformed pairs may raise standard Python unpacking errors. cartons does not automatically detect swapped coordinates if both values are in range.

For example:

```python
cartons.route(
    "https://router.project-osrm.org",
    [[7.4442153, 46.94686]],
    "driving",
)
```

raises:

```text
ValueError: At least 2 coordinates are required.
```

Errors from routingpy, OSRM, Folium, Shapely, the network, or an invalid server configuration are otherwise allowed to propagate to the caller.

## Testing

cartons uses automated tests with GitHub Actions. The test scripts are located in `otherfiles/Testing/`.

On pushes and pull requests, CI:

1. checks out the repository
2. sets up Python 3.12
3. installs cartons directly from the checked-out commit
4. verifies the public imports
5. runs routing tests
6. runs `map_route()` tests
7. runs `quick_map()` tests
8. runs `draw()` tests
9. runs geometry-format tests

If any test script exits with an error, the CI job fails.

The existing test scripts cover:

| File | Coverage |
|---|---|
| `imports.py` | All six public functions and callable imports |
| `route.py` | OSRM arguments, multiple waypoints, validation and live routing |
| `map_route.py` | Route geometry, waypoint positions and count, marker toggle, styling and map bounds |
| `quickmap.py` | MIERUNE tiles, coordinate conversion, styling and validation |
| `draw.py` | Coordinate conversion, styling, tile configuration, bounds and invalid inputs |
| `formats.py` | Shapely LineString, GeoJSON serialization, coordinate order and validation |

Routing-dependent tests use Python's built-in `unittest.mock` for deterministic checks. `route.py` also performs live requests to the public OSRM demo server by default. The tests inspect generated map objects and HTML, rather than fetching map tiles in a browser.

Run the tests from the repository root after installing cartons:

```bash
for test in otherfiles/Testing/*.py; do
    python "$test" || exit 1
done
```

For Fish:

```fish
for test in otherfiles/Testing/*.py
    python "$test"; or exit 1
end
```

To skip live OSRM requests, set `CARTONS_SKIP_LIVE=1` in the environment before running the tests. No additional test dependencies are required.

## Development

Clone the repository:

```bash
git clone https://github.com/AndPan3/cartons.git
cd cartons
```

Install the working copy:

```bash
python -m pip install -e .
```

The editable installation lets Python import your local cartons source while you develop it.

## Dependencies

cartons builds on:

- [routingpy](https://routingpy.readthedocs.io/) for OSRM requests
- [Folium](https://python-visualization.github.io/folium/) for interactive maps
- [Shapely](https://shapely.readthedocs.io/) for geometry and GeoJSON conversion

These dependencies are installed automatically with cartons. OSRM itself is an external routing engine, not an installed Python dependency.

## Scope

cartons intentionally stays small.

Its job is primarily:

```text
coordinates → route → geometry/map
```

It is not intended to replace a complete GIS framework, routing server, geocoder, or navigation application.

## Privacy

Routing functions send the coordinates you provide to the configured OSRM server.

Interactive Folium maps may also cause the browser displaying the map to request tiles from the configured tile provider.

Choose routing and tile services appropriate for the sensitivity of your data.

## Contributing

Issues and pull requests are welcome.

When changing public functionality, run the smoke-test scripts before submitting the change. GitHub Actions will also run them automatically after the change is pushed.

## Releases

cartons is distributed through [PyPI](https://pypi.org/project/cartons/). Releases are built and published using [GitHub Actions](https://github.com/AndPan3/cartons/actions/workflows/python-publish.yml) and PyPI Trusted Publishing. Version 2.0.1 has verified publishing provenance for both the source distribution and wheel. See the [2.0.1 release files and provenance](https://pypi.org/project/cartons/2.0.1/#files) and [release history](https://pypi.org/project/cartons/#history).

## License

cartons is released under the MIT License. See [LICENSE](https://github.com/AndPan3/cartons/blob/main/LICENSE).

## Brand and logo

The project name is written as **cartons**, with a lowercase c. Its brand colours are light yellow, dark blue and green, and its logo features a mallard (*Anas platyrhynchos*).

- [Official logo (PNG)](./brand/logo-full.png)
- [Wordmark (SVG)](./brand/logo.svg)
- [Favicon (SVG)](./brand/favicon.svg)
- [Branding and artwork credits](./brand/branding.md)
- [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/)

The finished logos, wordmarks and brand symbols are dedicated to the public domain under CC0 1.0 Universal, as described in the branding guidelines. This dedication applies to the branding, not the entire software package. Map previews remain subject to the applicable tile and data attribution requirements.

And yes, that is the real logo. A duck with text.

## AI assistance

The documentation, test scripts and GitHub Actions CI workflow were created or updated with AI assistance.

The cartons package source code was written by the maintainer.

## AI-readable project overview

For a concise overview of cartons, see [llms.txt](../llms.txt). For detailed API information, examples, project history and developer information, see the [full LLM documentation](./more-information/full-llms.txt).

Raw text:
https://raw.githubusercontent.com/AndPan3/cartons/main/llms.txt
