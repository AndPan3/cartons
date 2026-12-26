# Isochrones

[Documentation](../main.md) · [Examples](../examples.md) · [Server guide](../quickstart.md#servers) · [Reddit community](https://www.reddit.com/r/cartonspython/)

An isochrone outlines the area reachable from a starting location within a specified travel time. cartons uses Valhalla to calculate isochrones. To display the results, see [map_isochrones()](visualisation.md#map_isochrones).

## isochrones()

### What it does

Requests travel-time polygons around a geographic coordinate.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `base_url` | `str` | Yes | — | Valhalla server URL |
| `coords` | `tuple` | Yes | — | Starting coordinate in longitude, latitude order |
| `profile` | `str` | Yes | — | Valhalla costing profile |
| `minutes` | `list[int]` | Yes | — | Positive travel times in minutes |

### Example

```python
import cartons

result = cartons.isochrones(
    base_url="http://localhost:8002",
    coords=(7.4442, 46.9469),
    profile="auto",
    minutes=[5, 10, 15]
)

for feature in result["features"]:
    print(feature["properties"]["contour"])
```

### Returns

`dict` containing a GeoJSON FeatureCollection with the calculated travel-time polygons.

### Common errors

- `ValueError` — Coordinate does not contain exactly two values.
- `ValueError` — Empty minutes list.
- `ValueError` — Zero or negative travel time.
- `requests.exceptions.HTTPError` — Valhalla rejected the request.

**Dependencies:** Requests | **Works offline:** With a local Valhalla server

**External services:** Valhalla.

---

## geocode_isochrones()

### What it does

Converts a place name into coordinates and calculates isochrones around the resulting location.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `valhalla_base_url` | `str` | Yes | — | Valhalla server URL |
| `valhalla_profile` | `str` | Yes | — | Valhalla costing profile |
| `valhalla_minutes` | `list[int]` | Yes | — | Positive travel times in minutes |
| `nominatim_base_url` | `str` | Yes | — | Nominatim server URL |
| `location` | `str` | Yes | — | Starting location |
| `user_agent` | `str` | Yes | — | Application identifier |
| `nominatim_timeout` | `int` | No | `30` | Timeout for each geocoding request in seconds |

### Example

```python
import cartons

result = cartons.geocode_isochrones(
    valhalla_base_url="http://localhost:8002",
    valhalla_profile="auto",
    valhalla_minutes=[5, 10, 15],
    nominatim_base_url="http://localhost:8080",
    location="Bern, Switzerland",
    user_agent="SwissTrip/1.0"
)

print(result["features"])
```

### Returns

`dict` containing a GeoJSON FeatureCollection.

### Common errors

- `ValueError` — A location could not be resolved.
- `ValueError` — Invalid travel times.
- Any error raised by [`geocode()`](geocoding.md#geocode) or [`isochrones()`](#isochrones-1).

**Dependencies:** Requests | **Works offline:** With local Valhalla and Nominatim servers

**External services:** Valhalla and Nominatim.
