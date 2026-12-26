# Quickstart

[Documentation](main.md) · [Installation](installation.md) · [Examples](examples.md) · [Reddit community](https://www.reddit.com/r/cartonspython/)

The first map works with the published 2.0.3.post1 release and the development branch. Pick **one** install command.

| Version | Command |
|---|---|
| Published release | `pip install cartons` |
| 3.1.0 development version for all examples on this page | `python -m pip install "git+https://github.com/AndPan3/cartons.git@cartons-dev"` |

See [Installation](installation.md) if you're setting up a Python environment.

## Draw your first map

```python
import cartons

bern = (7.4442, 46.9469)
zurich = (8.5417, 47.3769)

m = cartons.draw([bern, zurich])
m.save("map.html")
```

Open `map.html` in a browser. You'll see a straight line from Bern to Zürich. The duck can fly that way. Your car probably can't.

To follow roads, use a routing server. The coordinates stay in [longitude, latitude order](coordinates.md).

## Servers

Installing cartons gives you a Python client. Your service supplies the road network or place data. Use a server that covers your locations and supports the profile you want.

| Service | Public API base URL | Where to learn more |
|---|---|---|
| OSRM | `https://router.project-osrm.org` | [Project](https://project-osrm.org/) · [Demo policy](https://github.com/Project-OSRM/osrm-backend/wiki/Demo-server) |
| Valhalla | `https://valhalla1.openstreetmap.de` | [Interactive demo](https://valhalla.openstreetmap.de/) · [API and usage](https://valhalla.github.io/valhalla/#demo-server) |
| Nominatim | `https://nominatim.openstreetmap.org` | [Project](https://nominatim.org/) · [Usage policy](https://operations.osmfoundation.org/policies/nominatim/) |

Pass a base URL to cartons. It adds paths such as `/route`, `/nearest`, `/locate`, `/search` and `/isochrone` for you. For Valhalla, notice the **1** in the API hostname.

### Using public services

- Read each provider's usage policy before sending requests. The [OSRM demo](https://map.project-osrm.org/about.html) permits at most one request per second. The Valhalla demo also limits traffic. OSRM `snap()` makes one request per coordinate without a delay; use a local server for batches or pace separate calls yourself.
- For public Nominatim, identify your application with a descriptive user agent, credit OpenStreetMap contributors and keep the whole application within one request per second. Cache repeated results. The delay between lookups in a single cartons call cannot coordinate concurrent calls.
- The routing helpers use fixed request headers. If your service requires custom identification headers, use a suitable proxy or your own deployment. Avoid sending private addresses to public demos.

### Server requirements

| Functions | Service needed |
|---|---|
| `draw()`, `markers()`, `merge()` and all [geometry functions](main.md#geometry) | None to create the object |
| `route()`, `snap()`, `quick_map()`, `map_route()` | OSRM or Valhalla |
| `linestring_route()`, `geojson_geometry()`, `route_export()` | OSRM or Valhalla |
| `geocode()`, `reverse_geocode()`, `map_geocode()` | Nominatim |
| `geocode_route()`, `map_geocode_route()` | Nominatim plus OSRM or Valhalla |
| `isochrones()`, `map_isochrones()` | Valhalla |
| `geocode_isochrones()`, `map_geocode_isochrones()` | Nominatim plus Valhalla |
| `request()` | The HTTP endpoint you choose |

Opening a saved map may still require internet access for tiles, JavaScript and CSS.

## Follow the roads

The examples below use **cartons 3.1.0** and assume you have local services with Swiss road data. Replace `localhost` and the port with your server's address as needed. Each example works independently.

### OSRM

Ask for the driving distance from Bern to Zürich.

```python
import cartons

result = cartons.route(
    "http://localhost:5000",
    [(7.4442, 46.9469), (8.5417, 47.3769)],
    profile="driving",
)
metres = result["routes"][0]["distance"]
print(f"{metres / 1000:.1f} km")
```

### Valhalla

Save a road map for the same two points. Set the profile to `"auto"` and the engine to `"valhalla"`.

```python
import cartons

m = cartons.quick_map(
    "http://localhost:8002",
    [(7.4442, 46.9469), (8.5417, 47.3769)],
    "auto",
    engine="valhalla",
    tooltip="Bern → Zürich",
)
m.save("road-route.html")
```

Compare `road-route.html` with `map.html`. The road route should bend around the network between the cities.

## Routing options

Pass these settings inside the `options` dictionary of `route()`. For `geocode_route()`, the dictionary is named `routing_options`.

| Setting | Effect |
|---|---|
| `{"geojson": True}` | Request geometry as coordinate arrays. |
| `{"trip": True}` | Ask the engine to optimise the stop order. |
| `{"matrix": True}` | Request pairwise travel information between stops. Check for unreachable pairs before doing arithmetic. |
| `{"costing_options": {"auto": {"use_highways": 0.5}}}` | Pass custom costing preferences to Valhalla. |

You can combine `trip` with `geojson`. A matrix cannot be combined with either. For response keys, see [reading route results](migration.md#read-a-route-response).

Next, try [a map with markers](examples.md#map_route) or [an isochrone map](examples.md#map_isochrones).

## Combine maps

Create a line and some labelled markers, then save them together. No routing server is required for this example.

```python
import cartons

coords = [(7.4442, 46.9469), (8.5417, 47.3769)]

line = cartons.draw(coords, tooltip="Bern → Zürich")
stops = cartons.markers(coords, ["Bern", "Zürich"])
m = cartons.merge([line, stops])
m.save("combined.html")
```

Hover over the line or markers to read their names. You can also merge routed maps and [isochrone maps](examples.md#map_isochrones).
