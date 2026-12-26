# Migrating from 2.0.3.post1 to 3.0.0

[Documentation](main.md) · [Installation](installation.md) · [Examples](examples.md) · [Reddit community](https://www.reddit.com/r/cartonspython/)

The biggest change is what you get back from `route()`. cartons now sends requests directly with Requests and returns the routing server's decoded JSON. Code that reads attributes such as `result.distance` needs updating.

## Update your imports

Import functions from `cartons` so you can use the public names even when the implementation moves.

| 2.0.3.post1 | 3.0.0 |
|---|---|
| `cartons.line_string_route()` | `cartons.linestring_route()` |
| `cartons.geo_json_geometry()` | `cartons.geojson_geometry()` |
| `from cartons.routing import route` | `from cartons import route` |
| `from cartons.quickmap import quick_map` | `from cartons import quick_map` |

If your project imports `routingpy` directly, declare it as a dependency of your project. The new version of cartons no longer installs it for you.

## Read a route response

The following examples use the same two points and a local OSRM server. Run each in the corresponding environment.

### Before · 2.0.3.post1

```python
import cartons

coords = [(7.4442, 46.9469), (8.5417, 47.3769)]
result = cartons.route("http://localhost:5000", coords, osrm_profile="driving")
print(result.distance, result.duration)
path = result.geometry
```

### After · 3.0.0

```python
import cartons

coords = [(7.4442, 46.9469), (8.5417, 47.3769)]
result = cartons.route(
    "http://localhost:5000",
    coords,
    profile="driving",
    options={"geojson": True},
)
road = result["routes"][0]
print(road["distance"], road["duration"])
path = road["geometry"]["coordinates"]
```

OSRM reports distance in metres and duration in seconds. Request GeoJSON to get coordinate arrays. By default, OSRM returns an encoded geometry string.

### Choose the right key

| Request | Where to look in the result |
|---|---|
| OSRM route | `result["routes"][0]` |
| OSRM optimised trip | `result["trips"][0]` |
| Valhalla route or optimised trip with `geojson=True` in the options | `result["routes"][0]` |
| Valhalla route with default options | `result["trip"]` |
| OSRM matrix | `result["durations"]` and `result["distances"]` |
| Valhalla matrix with the standard response format | `result["sources_to_targets"]` |

For a line you can use in Shapely, call `linestring_route()` directly. It requests GeoJSON and handles the route and trip keys for you.

## Check profile and marker arguments

- For `route()`, `linestring_route()` and `geojson_geometry()`, rename the keyword `osrm_profile` to `profile`. The first three positional arguments keep their order.
- `map_route()` and `quick_map()` still use `osrm_profile`, including when you select Valhalla.
- In `map_route()`, `engine` now comes before `marker`. An old eighth positional argument of `False` would be read as the engine. Pass `marker=False` by name.

```python
import cartons

m = cartons.map_route(
    "http://localhost:5000",
    [(7.4442, 46.9469), (8.5417, 47.3769)],
    "driving", "blue", 5,
    "https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp",
    "© MIERUNE · © OpenMapTiles · © OpenStreetMap contributors",
    marker=False,
)
m.save("without-markers.html")
```

## Check the result

Try a familiar route. Compare the distance and duration, open the map and check that the line follows the roads. The [coordinate order](coordinates.md) is still longitude first. `draw()`, `quick_map()` and `map_route()` still return Folium maps.

See [Find a function](main.md#find-a-function) for geocoding, isochrones, geometry operations and the new export formats.

## From 3.0.0 to 3.1.0

The existing function arguments and return structures remain compatible. No dependencies have been added.

- [`snap()`](api/routing.md#snap) finds nearby routable road locations using OSRM or Valhalla.
- [`markers()`](api/visualisation.md#markers) draws coordinates with optional labels.
- [`merge()`](api/visualisation.md#merge) combines layers from existing maps.
- `map_route()`, `quick_map()` and `draw()` accept the optional string argument `tooltip`.
- `map_geocode()` now labels markers with the requested place names. `map_geocode_route()` labels the line with the requested waypoint names by default; pass `tooltip=False` to disable it.
