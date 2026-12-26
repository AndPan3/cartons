# Examples

[Documentation](main.md) · [Installation](installation.md) · [Server guide](quickstart.md#servers) · [Reddit community](https://www.reddit.com/r/cartonspython/)

Each example runs on its own with the [3.1.0 development version](installation.md#install-from-github). For a first try without a server, jump to [Geometry](#geometry).

The routing examples assume OSRM on port 5000 and Valhalla on port 8002 with Swiss road data. Replace the URLs if your services run elsewhere. Open the saved HTML files in your browser to view the maps.

## map_route

Draw the drive from Bern to Zürich. The markers show your original waypoints. The blue line follows the route returned by OSRM.

```python
import cartons

m = cartons.map_route(
    base_url="http://localhost:5000",
    coords=[(7.4442, 46.9469), (8.5417, 47.3769)],
    osrm_profile="driving",
    color="blue",
    weight=5,
    tiles="https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp",
    attribution="© MIERUNE · © OpenMapTiles · © OpenStreetMap contributors",
    marker=True,
    tooltip="Bern → Zürich",
)
m.save("route.html")
```

Set `marker=False` to keep only the route line. Hover over the line to see its tooltip. Check the [MIERUNE tile credits](https://mierune.github.io/tiles/) and your routing provider's requirements before publishing.

## map_isochrones

An isochrone outlines the area you can reach within a given travel time. Ask Valhalla for three driving-time contours around Bern. Hover over the coloured areas to see the time in minutes.

```python
import cartons

m = cartons.map_isochrones(
    base_url="http://localhost:8002",
    coords=(7.4442, 46.9469),
    profile="auto",
    minutes=[5, 10, 15],
    tiles="https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp",
    attribution="© MIERUNE · © OpenMapTiles · © OpenStreetMap contributors",
)
m.save("isochrones.html")
```

## route

Read the distance and duration of the first OSRM route. The last line prints the first three coordinate pairs along the road.

```python
import cartons

result = cartons.route(
    "http://localhost:5000",
    [(7.4442, 46.9469), (8.5417, 47.3769)],
    "driving",
    options={"geojson": True},
)
road = result["routes"][0]
print(f'{road["distance"] / 1000:.1f} km')
print(f'{road["duration"] / 60:.0f} minutes')
print(road["geometry"]["coordinates"][:3])
```

For optimised trips and matrices, check [which response key to use](migration.md#choose-the-right-key).

## snap

Find the nearest routable road for two points using Valhalla. Each result contains candidate edges and their snapped coordinates.

```python
import cartons

results = cartons.snap(
    "http://localhost:8002",
    [(7.9435, 47.2875), (8.0450, 47.3925)],
    "auto",
)
for result in results:
    if result["edges"]:
        edge = result["edges"][0]
        print(edge["correlated_lon"], edge["correlated_lat"])
```

For OSRM, pass its base URL, the driving profile and `engine="osrm"`. The [snap reference](api/routing.md#snap) explains the different response structures.

## markers

Display two locations without a geocoding or routing server. The strings correspond to the coordinates in the same order.

```python
import cartons

m = cartons.markers(
    [(7.4442, 46.9469), (8.5417, 47.3769)],
    ["Bern", "Zürich"],
)
m.save("markers.html")
```

## merge

Combine a routed line, a travel-time area and markers in a single map. Hover over the line, polygons and markers to identify each feature.

```python
import cartons

bern = (7.4442, 46.9469)
zurich = (8.5417, 47.3769)
route = cartons.quick_map(
    "http://localhost:5000", [bern, zurich], "driving",
    tooltip="Bern → Zürich",
)
iso = cartons.map_isochrones(
    "http://localhost:8002", bern, "auto", [5, 10, 15],
    "OpenStreetMap", "© OpenStreetMap contributors",
)
stops = cartons.markers([bern, zurich], ["Bern", "Zürich"])

m = cartons.merge(
    [route, iso, stops],
    tiles="OpenStreetMap",
    attr="© OpenStreetMap contributors",
)
m.save("combined.html")
```

## geocode

Look up Bern with Nominatim. Enter a user agent identifying your own application when prompted. Include the application name, version and a real contact URL or email address. Follow the [public server policy](https://operations.osmfoundation.org/policies/nominatim/).

```python
import cartons

agent = input("Your application's user agent: ").strip()
lon, lat = cartons.geocode(
    base_url="https://nominatim.openstreetmap.org",
    location="Bern, Switzerland",
    user_agent=agent,
    parse=True,
)
print(lon, lat)
print("© OpenStreetMap contributors")
```

With `parse=True`, cartons returns the first match as a pair of floats and raises `ValueError` if there is no match. Leave out `parse` to inspect the original list of results, which can be empty.

## request

Check the status code of a web page. The `status` output lets you inspect HTTP errors such as 404 directly. Connection failures and timeouts can still raise exceptions.

```python
import cartons

status = cartons.request("GET", "https://example.com", output="status", timeout=10)
print(status)
```

## Geometry

These examples use Shapely through cartons. Both run locally.

### Find the centre of a line

```python
import cartons

centre = cartons.centroid([(7, 47), (8, 47)])
print(centre)  # POINT (7.5 47)
```

For this straight segment the centroid is the midpoint. For a bent line the centroid can lie away from the line itself.

### Check whether two lines intersect

```python
import cartons

line_a = [(7, 47), (8, 48)]
line_b = [(7, 48), (8, 47)]

print(cartons.intersects([line_a, line_b]))  # True
```

This checks whether the two geometries share a point in the plane. Two roads can cross on a map even when one runs over a bridge and there is no junction.
