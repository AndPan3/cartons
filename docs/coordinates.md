# Coordinates

[Documentation](main.md) · [Quickstart](quickstart.md)

## Longitude first

Give cartons geographic coordinates in **(longitude, latitude)** order, in decimal degrees. Longitude runs east and west. Latitude runs north and south.

```python
bern = (7.4442, 46.9469)
zurich = (8.5417, 47.3769)
waypoints = [bern, zurich]
```

Use one pair for a point or the centre of an isochrone. Use at least two pairs for a route or a line. For `snap()` and `markers()`, pass a list with one or more pairs, even if you only have one point. `reverse_geocode()` specifically requires a two-item tuple.

## Check your input

| Value | Accepted range | Bern |
|---|---|---|
| Longitude | −180 to 180 | 7.4442 |
| Latitude | −90 to 90 | 46.9469 |

Both `(7.4442, 46.9469)` and `(46.9469, 7.4442)` pass a range check. Only the first pair lands in Bern. If a route starts thousands of kilometres away, check the order before changing the server.

The shared validator for routes, lines, `draw()`, `snap()` and `markers()` accepts integers and floats within these ranges. It rejects booleans and numeric strings. Single-point functions such as `point()`, `isochrones()` and `reverse_geocode()` do less validation, so check the values before passing them in.

## Maps and GeoJSON

| Where the pair goes | Order for Bern |
|---|---|
| cartons, GeoJSON or a Shapely point | `(7.4442, 46.9469)` |
| A marker added directly with Folium | `(46.9469, 7.4442)` |

cartons swaps the values internally when drawing a map. If you add a marker yourself, swap them once at the Folium call.

```python
import cartons
import folium

bern = (7.4442, 46.9469)
m = cartons.draw([bern, (8.5417, 47.3769)])
lon, lat = bern
folium.Marker([lat, lon], tooltip="Bern").add_to(m)
m.save("bern.html")
```

## Coordinate systems

For geographic inputs, use WGS 84 (EPSG:4326) in the longitude-first order shown above. If your source uses Swiss LV95 (EPSG:2056), transform the easting and northing to longitude and latitude before calling cartons. Swapping the two numbers alone cannot convert metres to degrees.

## Measurement units

Shapely calculations use a flat coordinate plane. With geographic inputs, `length()` and `distance()` return values in degrees. `buffer()` and `simplify()` take their radius or tolerance in the same units.

```python
import cartons

print(cartons.length([(7, 47), (8, 47)]))  # 1.0 degree
```

To find **driving distance in metres**, read the [OSRM route result](examples.md#route). To measure a geometry in metres, project it into a suitable metric coordinate system and perform the calculation directly in Shapely.

## Questions?

Check our [Reddit community](https://www.reddit.com/r/cartonspython/) out!
