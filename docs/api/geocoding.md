# Geocoding

[Documentation](../main.md) · [Examples](../examples.md) · [Server guide](../quickstart.md#servers) · [Reddit community](https://www.reddit.com/r/cartonspython/)

cartons supports forward and reverse geocoding through Nominatim-compatible servers. The examples assume a local Nominatim service on port 8080.

When using a public server, follow its [usage policy](https://operations.osmfoundation.org/policies/nominatim/) and provide a descriptive user agent identifying your application.

## geocode()

### What it does

Converts a human-readable address or place name into geographic coordinates. The search requests a maximum of one result.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `base_url` | `str` | Yes | — | Nominatim server URL |
| `location` | `str` | Yes | — | Address or place name |
| `user_agent` | `str` | Yes | — | Application identifier |
| `parse` | `bool` | No | `False` | Extract the coordinate pair |
| `timeout` | `int` | No | `30` | Request timeout in seconds |

### Example

```python
import cartons

coords = cartons.geocode(
    base_url="http://localhost:8080",
    location="Bern, Switzerland",
    user_agent="SwissTrip/1.0",
    parse=True
)

print(coords)
```

### Returns

| Setting | Return type | Content |
|---|---|---|
| `parse=False` | `list` | Original decoded search response |
| `parse=True` | `tuple[float, float]` | Longitude and latitude |

### Common errors

- `ValueError` — Blank location.
- `ValueError` — Blank user agent.
- `ValueError` — Empty result when parsing is enabled.

**Dependencies:** Requests | **Works offline:** With a local geocoding server

**External services:** Nominatim.

---

## reverse_geocode()

### What it does

Finds an address associated with a geographic coordinate pair.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `base_url` | `str` | Yes | — | Nominatim server URL |
| `coord` | `tuple` | Yes | — | Longitude and latitude |
| `user_agent` | `str` | Yes | — | Application identifier |
| `parse` | `bool` | No | `False` | Extract the address |
| `timeout` | `int` | No | `30` | Request timeout in seconds |

### Example

```python
import cartons

name, address = cartons.reverse_geocode(
    base_url="http://localhost:8080",
    coord=(7.4442, 46.9469),
    user_agent="SwissTrip/1.0",
    parse=True
)

print(name)
print(address)
```

### Returns

| Setting | Return type | Content |
|---|---|---|
| `parse=False` | `dict` | Original decoded response |
| `parse=True` | `tuple[str, dict]` | Display name and address dictionary |

### Common errors

- `ValueError` — Coordinate is not a tuple.
- `ValueError` — Coordinate does not contain exactly two values.
- `ValueError` — Blank user agent or empty parsed result.
- `KeyError` — Response lacks the expected address fields.

**Dependencies:** Requests | **Works offline:** With a local geocoding server

**External services:** Nominatim.
