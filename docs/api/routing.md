# Routing

[Documentation](../main.md) · [Examples](../examples.md) · [Server guide](../quickstart.md#servers) · [Reddit community](https://www.reddit.com/r/cartonspython/)

cartons supports OSRM and Valhalla. OSRM is the default engine. Use the [base URL of your server](../quickstart.md#servers) and supply [longitude, latitude pairs](../coordinates.md).

## route()

### What it does

Calculates routes, optimised trips or travel matrices between supplied coordinates.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `base_url` | `str` | Yes | — | Routing server URL |
| `coords` | `list` | Yes | — | Two or more coordinate pairs |
| `profile` | `str` | Yes | — | Routing profile, e.g. `"driving"` for OSRM or `"auto"` for Valhalla |
| `engine` | `str` | No | `"osrm"` | Routing engine, `"osrm"` or `"valhalla"` |
| `options` | `dict` or `None` | No | `None` | Additional routing options |

### Routing options

| Option | Type | Default | Description |
|---|---|---|---|
| `geojson` | `bool` | `False` | Request GeoJSON geometry |
| `trip` | `bool` | `False` | Optimise waypoint order |
| `matrix` | `bool` | `False` | Calculate pairwise travel information |
| `costing_options` | `dict` or `None` | `None` | Additional Valhalla costing settings |

> **Important** — `trip` and `matrix` are mutually exclusive. Matrices cannot be combined with `geojson`.

### Example

```python
import cartons

result = cartons.route(
    base_url="http://localhost:5000",
    coords=[
        (7.4442, 46.9469),
        (8.5417, 47.3769)
    ],
    profile="driving",
    engine="osrm",
    options={"geojson": True}
)

print(result["routes"][0]["distance"])
```

### Returns

`dict` containing the routing server's decoded JSON response.

| Request | Response key |
|---|---|
| OSRM route | `routes` |
| OSRM trip | `trips` |
| OSRM matrix | `durations`, `distances` |
| Valhalla standard route | `trip` |
| Valhalla GeoJSON route | `routes` |
| Valhalla GeoJSON optimised trip | `routes` |
| Valhalla standard matrix | `sources_to_targets` |

### Common errors

- `ValueError` — Unsupported routing engine.
- `ValueError` — Invalid coordinates.
- `ValueError` — Incompatible routing options.
- `requests.exceptions.Timeout` — Request timed out.

**Dependencies:** Requests | **Works offline:** With a local routing server

**External services:** OSRM or Valhalla.

---

## geocode_route()

### What it does

Converts place names into coordinates before calculating a route, optimised trip or matrix.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `requested_waypoints` | `list[str]` | Yes | — | Two or more locations to visit |
| `routing_base_url` | `str` | Yes | — | Routing server URL |
| `routing_profile` | `str` | Yes | — | Routing profile, e.g. `"driving"` for OSRM or `"auto"` for Valhalla |
| `routing_engine` | `str` | Yes | — | Routing engine, `"osrm"` or `"valhalla"` |
| `routing_options` | `dict` | Yes | — | [Routing options](routing.md#routing-options). Pass `{}` for defaults |
| `geocoding_base_url` | `str` | Yes | — | Nominatim server URL |
| `geocoding_user_agent` | `str` | Yes | — | Application identifier |
| `geocoding_timeout` | `int` | No | `30` | Timeout for each geocoding request in seconds |
| `geocoding_interval` | `float` | No | `1.0` | Delay between lookups in seconds |

### Example

```python
import cartons

result = cartons.geocode_route(
    requested_waypoints=[
        "Bern, Switzerland",
        "Zürich, Switzerland"
    ],
    routing_base_url="http://localhost:5000",
    routing_profile="driving",
    routing_engine="osrm",
    routing_options={},
    geocoding_base_url="http://localhost:8080",
    geocoding_user_agent="SwissTrip/1.0"
)

print(result["routes"][0]["duration"])
```

### Returns

`dict` containing the routing response. The structure follows the same rules as [`route()`](#route).

### Common errors

- `ValueError` — Fewer than two waypoints.
- `ValueError` — Negative geocoding interval.
- `ValueError` — A location could not be resolved.
- Any error raised by [`route()`](#route) or [`geocode()`](geocoding.md#geocode).

**Dependencies:** Requests | **Works offline:** With local routing and geocoding servers

**External services:** Nominatim and either OSRM or Valhalla.
