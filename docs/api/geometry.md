# Geometry

[Documentation](../main.md) · [Examples](../examples.md) · [Server guide](../quickstart.md#servers) · [Reddit community](https://www.reddit.com/r/cartonspython/)

cartons provides geometry operations using Shapely. All functions in this category run locally. A `Coordinates` input is a sequence of at least two [longitude, latitude pairs](../coordinates.md).

> **Important** — Geometry operations use the units of the supplied coordinates. With geographic coordinates, distances and lengths are expressed in degrees. Use a [routing response](routing.md#route) for road distance in metres.

## point()

### What it does

Creates a Shapely Point from a coordinate pair.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `coord` | Coordinate pair | Yes | — | Longitude and latitude |

### Example

```python
import cartons

print(cartons.point((7, 47)))
```

```text
POINT (7 47)
```

### Returns

`shapely.Point`

### Common errors

- `TypeError` or `ValueError` — Invalid point input.

**Dependencies:** Shapely | **Works offline:** Yes

**External services:** None.

---

## linestring()

### What it does

Creates a Shapely LineString by connecting the supplied coordinates in order.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `coords` | `Coordinates` | Yes | — | Two or more coordinate pairs |

### Example

```python
import cartons

line = cartons.linestring([
    (7, 47),
    (8, 47),
    (9, 47)
])

print(line)
```

```text
LINESTRING (7 47, 8 47, 9 47)
```

### Returns

`shapely.LineString`

### Common errors

- `ValueError` — Insufficient coordinates or values outside the accepted geographic ranges.

**Dependencies:** Shapely | **Works offline:** Yes

**External services:** None.

---

## simplify()

### What it does

Reduces the number of vertices in a line while preserving its general shape and topology.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `coords` | `Coordinates` | Yes | — | Two or more coordinate pairs |
| `tolerance` | `int` or `float` | Yes | — | Positive simplification tolerance in coordinate units |

### Example

```python
import cartons

coords = [(7, 47), (8, 47), (9, 47)]

print(cartons.simplify(coords, 0.01))
```

```text
LINESTRING (7 47, 9 47)
```

### Returns

A simplified `shapely.LineString`.

### Common errors

- `ValueError` — Zero, negative or non-numeric tolerance.
- `ValueError` — Invalid or insufficient coordinates.

**Dependencies:** Shapely | **Works offline:** Yes

**External services:** None.

---

## bounds()

### What it does

Calculates the smallest axis-aligned bounding rectangle containing a line.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `coords` | `Coordinates` | Yes | — | Two or more coordinate pairs |

### Example

```python
import cartons

coords = [(7, 47), (8, 47), (9, 47)]

print(cartons.bounds(coords))
```

```text
[7.0, 47.0, 9.0, 47.0]
```

### Returns

A list in the order `[min_lon, min_lat, max_lon, max_lat]`.

### Common errors

- `ValueError` — Invalid or insufficient coordinates.

**Dependencies:** Shapely | **Works offline:** Yes

**External services:** None.

---

## centroid()

### What it does

Calculates the geometric centre of a line, weighted by segment length.

The resulting point may lie outside the line itself.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `coords` | `Coordinates` | Yes | — | Two or more coordinate pairs |

### Example

```python
import cartons

coords = [(7, 47), (8, 47), (9, 47)]

print(cartons.centroid(coords))
```

```text
POINT (8 47)
```

### Returns

`shapely.Point`

### Common errors

- `ValueError` — Invalid or insufficient coordinates.

**Dependencies:** Shapely | **Works offline:** Yes

**External services:** None.

---

## buffer()

### What it does

Creates a polygonal area around a line using a specified radius.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `coords` | `Coordinates` | Yes | — | Two or more coordinate pairs |
| `radius` | `int` or `float` | Yes | — | Buffer distance in coordinate units |
| `single_sided` | `bool` | No | `False` | Create a buffer on one side only |

### Example

```python
import cartons

coords = [(7, 47), (8, 47)]

area = cartons.buffer(
    coords,
    radius=0.01,
    single_sided=False
)

print(area.geom_type)
```

```text
Polygon
```

### Returns

A Shapely polygonal geometry.

### Common errors

- `ValueError` — Invalid or insufficient coordinates.
- `TypeError` — Unsupported radius type.

A zero or negative radius can produce an empty geometry when using a normal two-sided line buffer.

**Dependencies:** Shapely | **Works offline:** Yes

**External services:** None.

---

## intersects()

### What it does

Checks whether two lines share at least one point.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `routes` | `list[Coordinates]` | Yes | — | Two lines to compare |

### Example

```python
import cartons

a = [(7, 47), (8, 48)]
b = [(7, 48), (8, 47)]

print(cartons.intersects([a, b]))
```

```text
True
```

### Returns

`bool`

### Common errors

- `ValueError` — Fewer than two lines supplied.
- `UserWarning` — More than two lines supplied. Only the first two are used.

**Dependencies:** Shapely | **Works offline:** Yes

**External services:** None.

---

## distance()

### What it does

Calculates the shortest planar distance between two lines. Intersecting lines have a distance of zero.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `routes` | `list[Coordinates]` | Yes | — | Two lines to compare |

### Example

```python
import cartons

a = [(7, 47), (9, 47)]
b = [(7, 48), (9, 48)]

print(cartons.distance([a, b]))
```

```text
1.0
```

### Returns

`float` representing the distance in coordinate units.

### Common errors

- `ValueError` — Fewer than two lines supplied.
- `UserWarning` — More than two lines supplied. Only the first two are used.

**Dependencies:** Shapely | **Works offline:** Yes

**External services:** None.

---

## length()

### What it does

Calculates the total planar length of a line by adding the lengths of its segments.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `coords` | `Coordinates` | Yes | — | Two or more coordinate pairs |

### Example

```python
import cartons

coords = [(7, 47), (8, 47), (9, 47)]

print(cartons.length(coords))
```

```text
2.0
```

### Returns

A floating-point scalar representing the line length in coordinate units.

### Common errors

- `ValueError` — Invalid or insufficient coordinates.

**Dependencies:** Shapely | **Works offline:** Yes

**External services:** None.

---

## reverse()

### What it does

Reverses the order of the vertices in a line.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `coords` | `Coordinates` | Yes | — | Two or more coordinate pairs |

### Example

```python
import cartons

coords = [(7, 47), (8, 47), (9, 47)]

print(cartons.reverse(coords))
```

```text
LINESTRING (9 47, 8 47, 7 47)
```

### Returns

A reversed `shapely.LineString`.

### Common errors

- `ValueError` — Invalid or insufficient coordinates.

**Dependencies:** Shapely | **Works offline:** Yes

**External services:** None.

---

## split()

### What it does

Splits a line at an existing coordinate. Use an interior vertex to divide the line into separate sections.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `coords` | `Coordinates` | Yes | — | Two or more coordinate pairs |
| `splitter` | Coordinate pair | Yes | — | An existing coordinate at which to split |

### Example

```python
import cartons

coords = [(7, 47), (8, 47), (9, 47)]

parts = cartons.split(coords, (8, 47))

for part in parts.geoms:
    print(part)
```

```text
LINESTRING (7 47, 8 47)
LINESTRING (8 47, 9 47)
```

### Returns

`shapely.GeometryCollection` containing the resulting line sections.

### Common errors

- `ValueError` — Splitter is absent from the original coordinates.
- `ValueError` — Invalid or insufficient coordinates.

**Dependencies:** Shapely | **Works offline:** Yes

**External services:** None.
