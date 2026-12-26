# cartons documentation

[README](../README.md) · [Migration from 2.0.x](#migrating-from-20x) · [Routing](#routing) · [Trips](#optimise-waypoint-order) · [Maps](#maps) · [Geometry](#geometry) · [Tests](#testing-and-development)

> [!IMPORTANT]
> This page was written during earlier development and is retained for historical context. For the current API and examples, see the [cartons 3.1.0 documentation](../docs/main.md). For cartons 2.0.3 (including 2.0.3.post1), please visit [PyPI](https://pypi.org/project/cartons/2.0.3.post1/) or the archived [README](https://github.com/AndPan3/cartons/blob/65f5f0d1f0a668032bf7522a70aad69eda2a2a46/README.md) and [documentation](https://github.com/AndPan3/cartons/blob/65f5f0d1f0a668032bf7522a70aad69eda2a2a46/otherfiles/documentation.md).

## Installation

Use Python 3.10 or newer. In a virtual environment, run the following from the repository root to install this checkout and its dependencies.

```bash
python -m pip install -e .
```

For a published version, use `python -m pip install cartons`. To check which copy Python imports, run `python -c "import cartons; print(cartons.__file__)"`.

cartons uses Requests for HTTP, Folium for interactive maps and Shapely for geometry. Use Shapely 2.x for the top-level `LineString` and `to_geojson` imports. Installing cartons does not install a routing server.

## Quick start

Run this setup once before the examples below. Substitute your own server URLs, without a trailing slash or the service path. You only need the server used by the example. These local addresses assume the services are running on the same machine and have Swiss map data.

```python
import cartons

osrm = "http://localhost:5000"
valhalla = "http://localhost:8002"
bern = (7.4442, 46.9469)
zurich = (8.5417, 47.3769)
basel = (7.5886, 47.5596)
luzern = (8.3059, 47.0502)
coords = [bern, zurich]
```

To calculate a driving route and print the distance and estimated travel time, use the first route returned by OSRM.

```python
result = cartons.route(osrm, coords, "driving")
first = result["routes"][0]
print(f'{first["distance"] / 1000:.2f} km')
print(f'{first["duration"] / 60:.1f} minutes')
```

## Coordinate order

Supply **longitude first, latitude second** throughout the public API. For Zürich, use `(8.5417, 47.3769)`. Reversing those values still passes range checks, but puts your starting point thousands of kilometres away.

- Provide a sequence of at least two pairs, such as a list of tuples or a list of lists. A generator has no length and won't work.
- Longitudes range from −180 to 180 and latitudes from −90 to 90, inclusive.
- Use integers or floats. Strings, booleans, NaN and infinities are rejected.
- Shapely and GeoJSON keep longitude first. The map functions swap each pair internally for Folium.

Use `draw()` if you already have the path. The other five functions send your waypoints to a routing server, which can snap them to nearby roads.

## Public API

| Function | What it returns | Optional routing controls |
|---|---|---|
| `route` | Parsed JSON dictionary | `engine`, `geojson`, `costing_options`, `trip` |
| `map_route` | Folium map with configurable styling | `engine` |
| `quick_map` | Folium map with default styling | `engine` |
| `draw` | Folium map of the supplied path | No routing request |
| `line_string_route` | Shapely LineString | `engine`, `costing_options` |
| `geo_json_geometry` | GeoJSON geometry string | `engine`, `costing_options` |

Only `route()` accepts `trip=True`. Each call to a routed map or geometry helper makes a fresh request. To reuse a response, see [Draw an existing trip](#draw-an-existing-trip).

## Routing

```text
route(base_url, coords, profile, engine="osrm", geojson=False,
      costing_options=None, trip=False)
```

Choose the URL and profile for the same engine. cartons trims whitespace and lowercases `engine` and `profile`. It checks the engine name but leaves profile support to your server. Custom profile names are lowercased too.

| Engine | Example profile | Normal request | With `trip=True` |
|---|---|---|---|
| `osrm` | `driving` | GET `/route/v1/{profile}/{coordinates}` | GET `/trip/v1/{profile}/{coordinates}` |
| `valhalla` | `auto`, `pedestrian`, `bicycle` | POST `/route` | POST `/optimized_route` |

OSRM receives semicolon-separated coordinate pairs and `overview=full`. Valhalla receives a JSON body containing `locations` and `costing`. Both use a 30-second Requests timeout and check HTTP status before parsing JSON.

### Read the response

`route()` returns the server's parsed JSON. The keys depend on the engine and options. **On Valhalla, `geojson=True` changes the entire response layout and the distance units.**

| Engine and mode | `geojson=False` (default) | `geojson=True` |
|---|---|---|
| OSRM route | `result["routes"][0]` | `result["routes"][0]` |
| OSRM trip | `result["trips"][0]` | `result["trips"][0]` |
| Valhalla route or optimised route | `result["trip"]` | `result["routes"][0]` on the tested server |

For an entry under `routes` or `trips`, `distance` is in metres and `duration` is in seconds. OSRM defaults to an encoded polyline in `geometry`. Request GeoJSON to access the coordinate pairs directly.

```python
result = cartons.route(osrm, coords, "driving", geojson=True)
geometry = result["routes"][0]["geometry"]
print(geometry["type"], geometry["coordinates"][:3])
```

Native Valhalla puts encoded shapes on individual legs. The summary uses seconds and, by default, kilometres.

```python
native = cartons.route(valhalla, coords, "auto", engine="valhalla")
summary = native["trip"]["summary"]
print(summary["length"], "km", summary["time"], "seconds")
print(native["trip"]["legs"][0]["shape"][:20])
```

For compatible geometry, cartons sends `format="osrm"` and `shape_format="geojson"` to Valhalla. This is also how the map and geometry helpers read Valhalla routes.

```python
result = cartons.route(valhalla, coords, "auto", engine="valhalla", geojson=True)
print(result["routes"][0]["geometry"]["coordinates"][:3])
```

### Valhalla costing options

Pass the whole options dictionary, including the costing model as the outer key. These preferences can change the route. They do not guarantee that a particular road type will be excluded. OSRM ignores `costing_options`.

```python
options = {"auto": {"use_highways": 0.0, "use_tolls": 0.0}}
result = cartons.route(
    valhalla, coords, "auto", engine="valhalla", costing_options=options
)
print(result["trip"]["summary"])
```

## Optimise waypoint order

Use `route(..., trip=True)`. There is no separate `cartons.trip()` function. Ordinary routing visits your stops in the order supplied. Trip optimisation lets the engine reorder them.

### OSRM roundtrip

OSRM returns to the start by default. Supply each stop once. The `waypoints` array stays in input order. Sort the input indices by `waypoint_index` to get the visiting order for a single trip. The closing return leg is included in the geometry.

```python
stops = [zurich, basel, luzern, bern]
names = ["Zürich", "Basel", "Luzern", "Bern"]
tour = cartons.route(osrm, stops, "driving", trip=True, geojson=True)
order = sorted(
    range(len(stops)),
    key=lambda i: tour["waypoints"][i]["waypoint_index"],
)
print(" → ".join(names[i] for i in order + order[:1]))
print(tour["trips"][0]["distance"] / 1000, "km")
```

### Valhalla optimised route

Valhalla keeps the first and last locations fixed and can reorder intermediate stops. Use at least four locations. For a loop, repeat the start as the final location.

```python
stops = [zurich, basel, luzern, bern, zurich]
optimised = cartons.route(
    valhalla, stops, "auto", engine="valhalla", trip=True, geojson=True
)
print(optimised["routes"][0]["distance"] / 1000, "km")
```

When comparing engines, give them equivalent endpoints and return legs. For details, see the [OSRM Trip service](https://project-osrm.org/docs/v5.15.2/api/#trip-service) and [Valhalla optimised route service](https://valhalla.github.io/valhalla/api/optimized/).

## Maps

All three map functions return a `folium.Map` fitted to the line. Call `.save("map.html")` to create an HTML file, then open it in a browser. You can also add your own Folium layers before saving.

### Quick map

```text
quick_map(base_url, coords, osrm_profile, engine="osrm")
```

Draws a red route with weight 5 on MIERUNE tiles without waypoint markers. The argument is called `osrm_profile` even when using Valhalla.

```python
m = cartons.quick_map(valhalla, coords, "auto", engine="valhalla")
m.save("quick.html")
```

### Configurable route map

```text
map_route(base_url, coords, osrm_profile, color, weight, tiles, attribution,
          engine="osrm", marker=True)
```

The line follows the returned geometry. Markers identify the original input coordinates, which may differ slightly from the snapped road positions. Set `marker=False` to hide them. Colour, weight, tiles and attribution are required.

```python
m = cartons.map_route(
    osrm, [bern, basel, zurich], osrm_profile="driving",
    color="purple", weight=7, tiles="OpenStreetMap",
    attribution="© OpenStreetMap contributors", marker=True,
)
m.save("custom.html")
```

### Draw existing coordinates

```text
draw(coords, color="blue", weight=5,
     tiles="https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp",
     attribution="© MIERUNE")
```

`draw()` connects adjacent points directly. It doesn't send an HTTP routing request. With only city centres as input, the line will happily cross a lake.

```python
m = cartons.draw([bern, luzern, zurich], color="green", weight=3)
m.save("direct.html")
```

### Draw an existing trip

Reuse the OSRM `tour` from above. Pass every point along the road geometry to `draw()`. Passing only the stops would draw straight lines between them.

```python
path = tour["trips"][0]["geometry"]["coordinates"]
cartons.draw(path, color="purple").save("tour.html")
```

For the Valhalla example, take `optimised["routes"][0]["geometry"]["coordinates"]` instead. The same technique works for routes calculated with custom costing options.

## Geometry

```text
line_string_route(base_url, coords, profile, engine="osrm", costing_options=None)
geo_json_geometry(base_url, coords, profile, engine="osrm", costing_options=None)
```

Both helpers request GeoJSON and use the first route. `line_string_route()` returns a Shapely LineString. Its coordinates are geographic degrees, so `line.length` is unsuitable for road distance in metres. Use the routing response for travel distance.

```python
line = cartons.line_string_route(osrm, coords, "driving")
print(line.geom_type, len(line.coords))
```

`geo_json_geometry()` returns a JSON **string** containing a LineString geometry. It has no Feature properties or route summary. Write it directly to a file. Calling `json.dumps()` on the string would encode it twice.

```python
import json
from pathlib import Path

raw = cartons.geo_json_geometry(
    valhalla, coords, "auto", engine="valhalla",
    costing_options={"auto": {"use_tolls": 0.0}},
)
print(json.loads(raw)["type"])
Path("route.geojson").write_text(raw, encoding="utf-8")
```

## Migrating from 2.0.x

| Earlier code | Current API |
|---|---|
| `result.distance` | `result["routes"][0]["distance"]` for ordinary OSRM routes |
| `result.duration` | `result["routes"][0]["duration"]` for ordinary OSRM routes |
| `result.geometry` | Pass `geojson=True`, then read `result["routes"][0]["geometry"]["coordinates"]` for ordinary routes |
| `osrm_profile=` on routing or geometry functions | Use `profile=` on `route()`, `line_string_route()` and `geo_json_geometry()` |
| Eighth positional argument to `map_route()` was a marker flag | Use `marker=False` or `marker=True` explicitly. That position now selects the engine. |
| Imports from `cartons.routing` or `cartons.quickmap` | Import the public functions directly from `cartons` |

The map functions keep the `osrm_profile` keyword. The public coordinate order is unchanged. Requests replaces RoutingPy. A new engine requires a matching server URL and profile.

## Errors

| Symptom | What to check |
|---|---|
| `ValueError` before any request | Check the number of points, numeric ranges and engine spelling. |
| `TypeError` while reading coordinates | Check for a missing sequence or a point that cannot be unpacked. |
| `requests.ConnectionError` or `requests.Timeout` | Check the host, port and server availability. |
| `requests.HTTPError` | Inspect the exception's `response.status_code` and `response.text` for the engine's explanation. |
| JSON decoding error | Check that the URL points to the routing API and returns JSON. |
| `KeyError` for `trip`, `trips` or `routes` | Match the engine and flags to the [response guide](#read-the-response). |

cartons does not retry failed requests or translate server errors. A successful HTTP status alone cannot guarantee that a response contains a usable route.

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

Routing can work without an internet connection if a reachable local OSRM or Valhalla server is available. `draw()` requires no routing server. To display maps completely offline, ensure the map tiles and any JavaScript, CSS or other assets required by the generated Folium HTML are available locally.

## Questions?
Check our [Reddit community](https://www.reddit.com/r/cartonspython/) out. Ask a question or find a post!
## Privacy

OSRM receives coordinates in the URL, which may appear in server logs. Valhalla receives them in the POST body. Saved HTML contains the coordinates needed to draw the map. Opening it may contact external tile and asset providers. Choose services and file-sharing settings appropriate for your data.

## Testing and development

The [CI workflow](../.github/workflows/tests.yml) installs the checkout on Python 3.12 and runs nine scripts on pushes and pull requests. After installation, run the same scripts from the repository root.

```bash
python otherfiles/Testing/imports.py
python otherfiles/Testing/route.py
python otherfiles/Testing/map_route.py
python otherfiles/Testing/quickmap.py
python otherfiles/Testing/draw.py
python otherfiles/Testing/snap.py
python otherfiles/Testing/markers.py
python otherfiles/Testing/merge.py
python otherfiles/Testing/formats.py
```

Tests use Python's `unittest` and intercept Requests at `Session.send`. They inspect prepared URLs and JSON payloads, exercise error handling, verify tooltips and merged map layers, and render real Folium HTML and Shapely geometries. They run without a live router. Verify server-specific profiles, snapping and optimisation separately with your own data.

## Contributing and releases

[Issues](https://github.com/AndPan3/cartons/issues) and pull requests are welcome. Include a small example with the engine, profile, flags and expected output. Remove private coordinates before sharing.

The [publishing workflow](../.github/workflows/python-publish.yml) runs when a GitHub release is published. See [PyPI release history](https://pypi.org/project/cartons/#history) for published versions.

## Preview

Existing route previews; map styles may differ from the current defaults.

### Geneva → Zürich

![Geneva to Zürich route](../img/img1.png)

### Bern → Zürich

![Bern to Zürich route](../img/img2.png)

### Route detail

![Zoomed route detail in Luzern](../img/img3.png)


## License

cartons is released under the MIT License. See [LICENSE](../LICENSE).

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

See the [short overview](../llms.txt) and [full LLM notes](more-information/full-llms.txt).
