# Formats and exports

[Documentation](../main.md) · [Examples](../examples.md) · [Server guide](../quickstart.md#servers) · [Reddit community](https://www.reddit.com/r/cartonspython/)

Convert route geometry into different representations for further processing, storage and interoperability. Each function requests a route from [OSRM or Valhalla](routing.md). Coordinates stay in [longitude, latitude order](../coordinates.md).

## linestring_route()

### What it does

Calculates a route or optimised trip and converts its geometry into a Shapely LineString.

GeoJSON is automatically requested from the routing server.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `base_url` | `str` | Yes | — | Routing server URL |
| `coords` | `Coordinates` | Yes | — | Two or more coordinate pairs |
| `profile` | `str` | Yes | — | Routing profile, e.g. `"driving"` for OSRM or `"auto"` for Valhalla |
| `engine` | `str` | No | `"osrm"` | Routing engine, `"osrm"` or `"valhalla"` |
| `options` | `dict` or `None` | No | `None` | Additional [routing options](routing.md#routing-options) |

### Example

```python
import cartons

line = cartons.linestring_route(
    "http://localhost:5000",
    [(7.4442, 46.9469), (8.5417, 47.3769)],
    "driving"
)

print(line.geom_type)
```

```text
LineString
```

### Returns

`shapely.LineString` containing the calculated route geometry.

### Common errors

- `ValueError` — Invalid coordinates or matrix routing requested.
- `KeyError` — Unexpected routing response structure.

**Dependencies:** Shapely, Requests | **Works offline:** With a local routing server

**External services:** OSRM or Valhalla.

---

## geojson_geometry()

### What it does

Calculates a route and serialises its geometry as a GeoJSON string.

The result contains the geometry itself, without additional Feature or FeatureCollection metadata.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `base_url` | `str` | Yes | — | Routing server URL |
| `coords` | `Coordinates` | Yes | — | Two or more coordinate pairs |
| `profile` | `str` | Yes | — | Routing profile, e.g. `"driving"` for OSRM or `"auto"` for Valhalla |
| `engine` | `str` | No | `"osrm"` | Routing engine, `"osrm"` or `"valhalla"` |
| `options` | `dict` or `None` | No | `None` | Additional [routing options](routing.md#routing-options) |

### Example

```python
import cartons
import json

geometry = cartons.geojson_geometry(
    "http://localhost:5000",
    [(7.4442, 46.9469), (8.5417, 47.3769)],
    "driving"
)

print(json.loads(geometry)["type"])
```

```text
LineString
```

### Returns

`str` containing a GeoJSON geometry.

### Common errors

- `ValueError` — Invalid routing options or coordinates.
- Any error raised by [`linestring_route()`](#linestring_route).

**Dependencies:** Shapely, Requests | **Works offline:** With a local routing server

**External services:** OSRM or Valhalla.

---

## route_export()

### What it does

Calculates a route and converts its geometry into a selected export format.

The function returns the converted data. You can write it to a file yourself.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `base_url` | `str` | Yes | — | Routing server URL |
| `coords` | `Coordinates` | Yes | — | Two or more coordinate pairs |
| `profile` | `str` | Yes | — | Routing profile, e.g. `"driving"` for OSRM or `"auto"` for Valhalla |
| `engine` | `str` | No | `"osrm"` | Routing engine, `"osrm"` or `"valhalla"` |
| `options` | `dict` or `None` | No | `None` | Additional [routing options](routing.md#routing-options) |
| `format` | `str` | No | `"wkt"` | Output format |

### Supported formats

| Format | Description | Return type |
|---|---|---|
| `wkt` | Well-Known Text | `str` |
| `wkb` | Well-Known Binary | `bytes` |
| `hex_wkb` | Hexadecimal WKB | `str` |
| `geojson` | GeoJSON geometry | `str` |
| `ragged_array` | Geometry type, coordinate array and offsets | `tuple` |

### Example

```python
import cartons

data = cartons.route_export(
    base_url="http://localhost:5000",
    coords=[
        (7.4442, 46.9469),
        (8.5417, 47.3769)
    ],
    profile="driving",
    format="wkb"
)

with open("route.wkb", "wb") as file:
    file.write(data)
```

### Returns

The exported route geometry in the requested format.

### Common errors

- `ValueError` — Unsupported export format.
- `ValueError` — Invalid coordinates or incompatible routing options.
- Any error raised by [`linestring_route()`](#linestring_route).

**Dependencies:** Shapely, Requests | **Works offline:** With a local routing server

**External services:** OSRM or Valhalla.
