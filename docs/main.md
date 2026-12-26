# cartons documentation

[Home](index.md) · [GitHub](https://github.com/AndPan3/cartons) · [PyPI](https://pypi.org/project/cartons/) · [Reddit community](https://www.reddit.com/r/cartonspython/)


## Guides

| Page | What you'll learn |
|---|---|
| [Installation](installation.md) | Choose a release, set up Python and check your installation. |
| [Quickstart](quickstart.md) | Save a first map, choose a server and calculate a route. |
| [Coordinates](coordinates.md) | Get longitude and latitude in order and interpret distances. |
| [Examples](examples.md) | Try self-contained Python examples. |
| [Migration](migration.md) | Update imports, arguments and route responses from 2.0.3.post1, or move from 3.0.0 to 3.1.0. |
| [FAQ](faq.md) | Troubleshoot common issues and meet the mallard. |
| [Testing](installation.md#run-the-tests) | Run the offline test scripts from the source checkout. |

## Find a function

All 31 functions are available with `import cartons`. Use the [server table](quickstart.md#server-requirements) to see which services each one needs.

### Routing

- [`route()`](api/routing.md#route) takes coordinates. Use [`geocode_route()`](api/routing.md#geocode_route) if you have place names.
- [`snap()`](api/routing.md#snap) finds nearby routable road locations.
- Both routing functions can request an optimised trip or a travel matrix. See [routing options](quickstart.md#routing-options).

### Geocoding

- [`geocode()`](api/geocoding.md#geocode) looks up a place by name.
- [`reverse_geocode()`](api/geocoding.md#reverse_geocode) finds an address near a coordinate pair.

### Isochrones

- [`isochrones()`](api/isochrones.md#isochrones-1) requests travel-time polygons around a point.
- [`geocode_isochrones()`](api/isochrones.md#geocode_isochrones) looks up a place name first. See [how to display the polygons](examples.md#map_isochrones).

### Visualisation

| To display… | Use |
|---|---|
| An existing path | [`draw()`](api/visualisation.md#draw) |
| A routed line with default styling | [`quick_map()`](api/visualisation.md#quick_map) |
| A route with optional markers and custom styling | [`map_route()`](api/visualisation.md#map_route) |
| Markers for supplied coordinates | [`markers()`](api/visualisation.md#markers) |
| Combine maps into one | [`merge()`](api/visualisation.md#merge) |
| Markers for place names | [`map_geocode()`](api/visualisation.md#map_geocode) |
| A route between named places | [`map_geocode_route()`](api/visualisation.md#map_geocode_route) |
| Travel-time polygons around coordinates or a named place | [`map_isochrones()`](api/visualisation.md#map_isochrones), [`map_geocode_isochrones()`](api/visualisation.md#map_geocode_isochrones) |

### Geometry

- Build a point or line with [`point()`](api/geometry.md#point) and [`linestring()`](api/geometry.md#linestring).
- Inspect a line with [`bounds()`](api/geometry.md#bounds), [`centroid()`](api/geometry.md#centroid) and [`length()`](api/geometry.md#length).
- Compare two lines with [`intersects()`](api/geometry.md#intersects) and [`distance()`](api/geometry.md#distance).
- Create new geometries with [`simplify()`](api/geometry.md#simplify), [`buffer()`](api/geometry.md#buffer), [`reverse()`](api/geometry.md#reverse) and [`split()`](api/geometry.md#split).

Try the [geometry examples](examples.md#geometry) and check the [measurement units](coordinates.md#measurement-units).

### Formats and exports

- [`linestring_route()`](api/formats.md#linestring_route) returns a Shapely LineString.
- [`geojson_geometry()`](api/formats.md#geojson_geometry) returns a GeoJSON geometry string.
- [`route_export()`](api/formats.md#route_export) returns a value in the selected format. Choose `wkt`, `wkb`, `hex_wkb`, `geojson` or `ragged_array`. Save the returned value yourself if you need a file.

### HTTP

Use [`request()`](api/http.md#request) to send an HTTP request and select the part of the response you need.

## Questions?

Check our [Reddit community](https://www.reddit.com/r/cartonspython/) out!
