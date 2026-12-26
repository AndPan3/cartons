# Visualisation

[Documentation](../main.md) · [Examples](../examples.md) · [Server guide](../quickstart.md#servers) · [Reddit community](https://www.reddit.com/r/cartonspython/)

cartons uses Folium to create interactive maps. All visualisation functions return a `folium.Map` object, allowing you to customise the map further or save it as an HTML file.

Supply coordinates in [longitude, latitude order](../coordinates.md). The examples use local [routing and geocoding servers](../quickstart.md#servers).

> **Offline maps** — You can generate HTML with local data and services. Viewing it completely offline also requires local map tiles, JavaScript and CSS. Check your [tile provider's attribution requirements](https://mierune.github.io/tiles/) before publishing.

## map_route()

### What it does

Calculates a route between two or more coordinates using OSRM or Valhalla and displays it on an interactive map. You can customise the route colour, thickness, map tiles, waypoint markers and the route tooltip.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `base_url` | `str` | Yes | — | Routing server URL |
| `coords` | `Coordinates` | Yes | — | Two or more coordinate pairs |
| `osrm_profile` | `str` | Yes | — | Routing profile, including Valhalla profiles |
| `color` | `str` | Yes | — | Line colour |
| `weight` | `int` | Yes | — | Line thickness |
| `tiles` | `str` | Yes | — | Tile provider or URL |
| `attribution` | `str` | Yes | — | Tile provider attribution |
| `engine` | `str` | No | `"osrm"` | Routing engine, `"osrm"` or `"valhalla"` |
| `marker` | `bool` | No | `True` | Add markers to the original waypoints |
| `tooltip` | `str` | No | `""` | Text displayed when hovering over the line. Leave empty to disable |

### Example

```python
import cartons

m = cartons.map_route(
    base_url="http://localhost:5000",
    coords=[
        (7.4442, 46.9469),
        (8.5417, 47.3769)
    ],
    osrm_profile="driving",
    color="blue",
    weight=5,
    tiles="https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp",
    attribution="© MIERUNE · © OpenMapTiles · © OpenStreetMap contributors",
    engine="osrm",
    marker=True,
    tooltip="Bern → Zürich"
)

m.save("route.html")
```

### Returns

`folium.Map` containing the calculated route and optional waypoint markers.

### Common errors

- `ValueError` — Invalid coordinates or unsupported engine.
- `requests.exceptions.ConnectionError` — Routing server unavailable.
- `requests.exceptions.HTTPError` — Routing server returned an HTTP error.

**Dependencies:** Folium, Requests | **Works offline:** With a local routing server

**External services:** OSRM or Valhalla, map tile provider when viewing.

---

## draw()

### What it does

Connects coordinates in the supplied order using straight lines. Useful for displaying existing paths without requesting a new route. An optional tooltip labels the line.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `coords` | `Coordinates` | Yes | — | Two or more coordinate pairs |
| `color` | `str` | No | `"blue"` | Line colour |
| `weight` | `int` | No | `5` | Line thickness |
| `tiles` | `str` | No | `"https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp"` | Tile provider or URL |
| `attribution` | `str` | No | `"© MIERUNE"` | Tile provider attribution |
| `tooltip` | `str` | No | `""` | Text displayed when hovering over the line. Leave empty to disable |

### Example

```python
import cartons

coords = [
    (7.4442, 46.9469),
    (8.3093, 47.0502),
    (8.5417, 47.3769)
]

m = cartons.draw(
    coords,
    color="purple",
    weight=4,
    tooltip="Existing path"
)

m.save("line.html")
```

### Returns

`folium.Map` containing a polyline connecting the supplied coordinates.

### Common errors

- `ValueError` — Fewer than two coordinates or invalid coordinate values.
- `ValueError` — Missing attribution for custom tiles where required by Folium.

**Dependencies:** Folium | **Works offline:** Yes, for map generation

**External services:** Map tile provider when viewing.

---

## quick_map()

### What it does

Calculates and displays a route using predefined styling.

- Red route line
- Line thickness of 5
- MIERUNE tiles
- Automatic map bounds
- No waypoint markers
- Optional route tooltip

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `base_url` | `str` | Yes | — | Routing server URL |
| `coords` | `Coordinates` | Yes | — | Two or more coordinate pairs |
| `osrm_profile` | `str` | Yes | — | Routing profile, including Valhalla profiles |
| `engine` | `str` | No | `"osrm"` | Routing engine, `"osrm"` or `"valhalla"` |
| `tooltip` | `str` | No | `""` | Text displayed when hovering over the line. Leave empty to disable |

### Example

```python
import cartons

m = cartons.quick_map(
    "http://localhost:8002",
    [(7.4442, 46.9469), (8.5417, 47.3769)],
    "auto",
    engine="valhalla",
    tooltip="Bern → Zürich"
)

m.save("quickmap.html")
```

### Returns

`folium.Map` containing the calculated route.

### Common errors

- `ValueError` — Invalid coordinates or unsupported engine.
- `requests.exceptions.HTTPError` — Routing request failed.

**Dependencies:** Folium, Requests | **Works offline:** With a local routing server

**External services:** OSRM or Valhalla, MIERUNE when viewing.

---

## map_geocode()

### What it does

Converts one or more place names into coordinates and displays each location as a marker on an interactive map. Hover over a marker to see the original place name.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `tiles` | `str` | Yes | — | Tile provider or URL |
| `attribution` | `str` | Yes | — | Tile provider attribution |
| `base_url` | `str` | Yes | — | Nominatim server URL |
| `locations` | `list[str]` | Yes | — | Locations to search |
| `user_agent` | `str` | Yes | — | Application identifier |
| `timeout` | `int` | No | `30` | Request timeout in seconds |
| `geocoding_interval` | `float` | No | `1.0` | Delay between lookups in seconds |

### Example

```python
import cartons

m = cartons.map_geocode(
    tiles="https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp",
    attribution="© MIERUNE · © OpenMapTiles · © OpenStreetMap contributors",
    base_url="http://localhost:8080",
    locations=[
        "Bern, Switzerland",
        "Zürich, Switzerland"
    ],
    user_agent="SwissTrip/1.0"
)

m.save("locations.html")
```

### Returns

`folium.Map` containing a labelled marker for each location. An unresolved location stops the call.

### Common errors

- `ValueError` — Empty location list.
- `ValueError` — Negative geocoding interval.
- `ValueError` — Location could not be resolved or user agent is blank.

**Dependencies:** Folium, Requests | **Works offline:** With a local geocoding server

**External services:** Nominatim, map tile provider when viewing.

---

## map_geocode_route()

### What it does

Calculates and displays a route between named locations. cartons geocodes the supplied locations, requests a route and draws the resulting geometry.

GeoJSON is enabled automatically without modifying the original options dictionary. By default, the route tooltip joins the requested waypoint names with arrows. For optimised trips, the label uses the original input order, not necessarily the order visited.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `requested_waypoints` | `list[str]` | Yes | — | Two or more locations to visit |
| `routing_base_url` | `str` | Yes | — | Routing server URL |
| `routing_profile` | `str` | Yes | — | Routing profile, e.g. `"driving"` for OSRM or `"auto"` for Valhalla |
| `routing_engine` | `str` | Yes | — | Routing engine, `"osrm"` or `"valhalla"` |
| `routing_options` | `dict` | Yes | — | [Routing options](routing.md#routing-options). Pass `{}` for defaults |
| `color` | `str` | Yes | — | Line colour |
| `weight` | `int`* | Yes | — | Line thickness |
| `tiles` | `str` | Yes | — | Tile provider or URL |
| `attribution` | `str` | Yes | — | Tile provider attribution |
| `geocoding_base_url` | `str` | Yes | — | Nominatim server URL |
| `geocoding_user_agent` | `str` | Yes | — | Application identifier |
| `geocoding_timeout` | `int` | No | `30` | Timeout for each geocoding request in seconds |
| `geocoding_interval` | `float` | No | `1.0` | Delay between lookups in seconds |
| `tooltip` | `bool` | No | `True` | Display the requested waypoint names on hover |

\* The current source annotates `weight` as `str`. Numeric values are recommended for Folium line weights.

### Example

```python
import cartons

m = cartons.map_geocode_route(
    requested_waypoints=[
        "Bern, Switzerland",
        "Zürich, Switzerland"
    ],
    routing_base_url="http://localhost:5000",
    routing_profile="driving",
    routing_engine="osrm",
    routing_options={},
    color="purple",
    weight=5,
    tiles="https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp",
    attribution="© MIERUNE · © OpenMapTiles · © OpenStreetMap contributors",
    geocoding_base_url="http://localhost:8080",
    geocoding_user_agent="SwissTrip/1.0",
    tooltip=True
)

m.save("geocoded-route.html")
```

### Returns

`folium.Map` containing the calculated route or optimised trip.

### Common errors

- `ValueError` — Fewer than two waypoints.
- `ValueError` — Matrix routing requested.
- `ValueError` — A location could not be resolved.
- `ValueError` — Negative geocoding interval.

**Dependencies:** Folium, Requests | **Works offline:** With local routing and geocoding servers

**External services:** Nominatim and either OSRM or Valhalla, map tile provider when viewing.

---

## map_isochrones()

### What it does

Displays areas reachable within specified travel times. Each contour is displayed as a coloured polygon with a tooltip showing the travel time in minutes.

A marker indicates the starting location.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `base_url` | `str` | Yes | — | Valhalla server URL |
| `coords` | `tuple` | Yes | — | Starting coordinate in longitude, latitude order |
| `profile` | `str` | Yes | — | Valhalla costing profile |
| `minutes` | `list[int]` | Yes | — | Positive travel times in minutes |
| `tiles` | `str` | Yes | — | Tile provider or URL |
| `attribution` | `str` | Yes | — | Tile provider attribution |

### Example

```python
import cartons

m = cartons.map_isochrones(
    base_url="http://localhost:8002",
    coords=(7.4442, 46.9469),
    profile="auto",
    minutes=[5, 10, 15],
    tiles="https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp",
    attribution="© MIERUNE · © OpenMapTiles · © OpenStreetMap contributors"
)

m.save("isochrones.html")
```

### Returns

`folium.Map` containing the travel-time polygons and starting marker.

### Common errors

- `ValueError` — Empty minutes list or non-positive travel times.
- `ValueError` — Coordinate pair has an incorrect length.
- `KeyError` — Required colour properties are missing from the response.

**Dependencies:** Folium, Requests | **Works offline:** With a local Valhalla server

**External services:** Valhalla, map tile provider when viewing.

---

## map_geocode_isochrones()

### What it does

Geocodes a named location and creates an interactive isochrone map around it.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `valhalla_base_url` | `str` | Yes | — | Valhalla server URL |
| `location` | `str` | Yes | — | Starting location |
| `valhalla_profile` | `str` | Yes | — | Valhalla costing profile |
| `minutes` | `list[int]` | Yes | — | Positive travel times in minutes |
| `tiles` | `str` | Yes | — | Tile provider or URL |
| `attribution` | `str` | Yes | — | Tile provider attribution |
| `nominatim_base_url` | `str` | Yes | — | Nominatim server URL |
| `user_agent` | `str` | Yes | — | Application identifier |
| `nominatim_timeout` | `int` | No | `30` | Timeout for each geocoding request in seconds |

### Example

```python
import cartons

m = cartons.map_geocode_isochrones(
    valhalla_base_url="http://localhost:8002",
    location="Bern, Switzerland",
    valhalla_profile="auto",
    minutes=[5, 10, 15],
    tiles="https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp",
    attribution="© MIERUNE · © OpenMapTiles · © OpenStreetMap contributors",
    nominatim_base_url="http://localhost:8080",
    user_agent="SwissTrip/1.0"
)

m.save("geocoded-isochrones.html")
```

### Returns

`folium.Map` containing the calculated travel-time polygons.

### Common errors

- `ValueError` — A location could not be resolved.
- `ValueError` — Invalid travel times.
- `requests.exceptions.HTTPError` — Geocoding or isochrone request failed.

**Dependencies:** Folium, Requests | **Works offline:** With local Valhalla and Nominatim servers

**External services:** Valhalla and Nominatim, map tile provider when viewing.

---

## merge()

### What it does

Combines geographical layers from multiple Folium maps into one map. For example, you can combine a route, an isochrone and a set of markers without generating them again.

cartons copies the layers, including their tooltips, without modifying the original maps. Existing top-level tile layers, viewport instructions and layer controls are skipped. The new map uses the selected tile provider and fits the combined geographical bounds.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `maps` | `list` | Yes | — | List of Folium maps to combine |
| `tiles` | `str` | No | `"https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp"` | Tile provider or URL |
| `attr` | `str` | No | `"Copyright: © MIERUNE"` | Tile provider attribution |

### Example

```python
import cartons

bern = (7.4442, 46.9469)
zurich = (8.5417, 47.3769)

line = cartons.draw([bern, zurich], tooltip="Bern → Zürich")
stops = cartons.markers([bern, zurich], ["Bern", "Zürich"])

m = cartons.merge(
    [line, stops],
    tiles="OpenStreetMap",
    attr="© OpenStreetMap contributors"
)

m.save("combined.html")
```

### Returns

`folium.Map` containing the combined layers and a single new basemap.

### Common errors

- `ValueError` — No geographical bounds in the combined map, e.g. an empty list or maps without geographical layers.
- `ValueError` — Missing attribution for custom tiles where required by Folium.

> **Note** — The same layer added more than once may be deduplicated because Folium identifies layers by their internal IDs.

**Dependencies:** Folium | **Works offline:** Yes, for map generation

**External services:** Map tile provider when viewing.

---

## markers()

### What it does

Displays one or more coordinates as markers on an interactive map. You can provide a tooltip for each marker or leave the tooltip list empty to display unlabelled markers.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `coords` | `list` | Yes | — | One or more coordinate pairs in longitude, latitude order |
| `tooltip` | `list` | Yes | — | Tooltip strings in coordinate order, or `[]` for no tooltips |
| `tiles` | `str` | No | `"https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp"` | Tile provider or URL |
| `attr` | `str` | No | `"Copyright: © MIERUNE"` | Tile provider attribution |

### Example

```python
import cartons

m = cartons.markers(
    coords=[(7.4442, 46.9469), (8.5417, 47.3769)],
    tooltip=["Bern", "Zürich"]
)

m.save("markers.html")
```

### Returns

`folium.Map` containing the requested markers, fitted to their locations with a maximum zoom of 16.

### Common errors

- `ValueError` — Empty coordinate list or invalid coordinates.
- `ValueError` — Non-empty tooltip list has a different length from the coordinate list.
- `ValueError` — Missing attribution for custom tiles where required by Folium.

**Dependencies:** Folium | **Works offline:** Yes, for map generation

**External services:** Map tile provider when viewing.
