# cartons documentation

[Home](index.md) · [GitHub](https://github.com/AndPan3/cartons) · [PyPI](https://pypi.org/project/cartons/)

## Guides

| Page | What you'll learn |
|---|---|
| [Installation](installation.md) | Choose a release, set up Python and check your installation. |
| [Quickstart](quickstart.md) | Save a first map, choose a server and calculate a route. |
| [Coordinates](coordinates.md) | Get longitude and latitude in order and interpret distances. |
| [Examples](examples.md) | Try seven self-contained Python examples. |
| [Migration](migration.md) | Update imports, arguments and route responses from 2.0.3.post1. |
| [FAQ](faq.md) | Troubleshoot common issues and meet the mallard. |

## Find a function

All 28 functions are available with `import cartons`. Use the [server table](quickstart.md#server-requirements) to see which services each one needs.

### Routing

- [`route()`](examples.md#route) takes coordinates. Use `geocode_route()` if you have place names.
- Both can request an optimised trip or a travel matrix. See [routing options](quickstart.md#routing-options).

### Geocoding

- [`geocode()`](examples.md#geocode) looks up a place by name.
- `reverse_geocode()` finds an address near a coordinate pair.

### Isochrones

- `isochrones()` requests travel-time polygons around a point.
- `geocode_isochrones()` looks up a place name first. See [how to display the polygons](examples.md#map_isochrones).

### Visualisation

| To display… | Use |
|---|---|
| An existing path | [`draw()`](quickstart.md#draw-your-first-map) |
| A routed line with default styling | [`quick_map()`](quickstart.md#valhalla) |
| A route with optional markers and custom styling | [`map_route()`](examples.md#map_route) |
| Markers for place names | `map_geocode()` |
| A route between named places | `map_geocode_route()` |
| Travel-time polygons around coordinates or a named place | [`map_isochrones()`](examples.md#map_isochrones), `map_geocode_isochrones()` |

### Geometry

- Build a point or line with `point()` and `linestring()`.
- Inspect a line with `bounds()`, `centroid()` and `length()`.
- Compare two lines with `intersects()` and `distance()`.
- Create new geometries with `simplify()`, `buffer()`, `reverse()` and `split()`.

Try the [geometry examples](examples.md#geometry) and check the [measurement units](coordinates.md#measurement-units).

### Formats and exports

- `linestring_route()` returns a Shapely LineString.
- `geojson_geometry()` returns a GeoJSON geometry string.
- `route_export()` returns a value in the selected format. Choose `wkt`, `wkb`, `hex_wkb`, `geojson` or `ragged_array`. Save the returned value yourself if you need a file.

### HTTP

Use [`request()`](examples.md#request) to send an HTTP request and select the part of the response you need.
