import folium
from cartons import draw

coords = [
    (13.388860, 52.517037),
    (7.907760, 47.349375),
    (13.397634, 52.529407)
]

expected = [[lat, lon] for lon, lat in coords]

m = draw(coords)

assert isinstance(m, folium.Map)

line = next(
    c for c in m._children.values()
    if isinstance(c, folium.PolyLine)
)

assert line.locations == expected
assert line.options["color"] == "blue"
assert line.options["weight"] == 5

bounds = next(
    c for c in m._children.values()
    if isinstance(c, folium.FitBounds)
)

assert bounds.bounds == expected

assert any(
    isinstance(c, folium.TileLayer)
    and "tile.mierune.co.jp" in c.tiles
    for c in m._children.values()
)

custom = draw(
    coords[:2],
    color="red",
    weight=10,
        tiles="https://tile.mierune.co.jp/mierune/{z}/{x}/{y}@2x.webp",
        attribution="Copyright: MIERUNEs",
)

line = next(
    c for c in custom._children.values()
    if isinstance(c, folium.PolyLine)
)

assert line.options["color"] == "red"
assert line.options["weight"] == 10
assert coords[0] == (13.388860, 52.517037)
assert "L.polyline" in m.get_root().render()

for invalid in (
    [],
    [(7, 47)],
    [(181, 47), (8, 48)],
    [(-181, 47), (8, 48)],
    [(7, 91), (8, 48)],
    [(7, -91), (8, 48)],
    [("7", 47), (8, 48)],
    [(7, "47"), (8, 48)],
    [(True, 47), (8, 48)],
    [(7, False), (8, 48)],
    [(float("nan"), 47), (8, 48)],
    [(7, float("nan")), (8, 48)],
    [(float("inf"), 47), (8, 48)],
    [(7, float("-inf")), (8, 48)],
    [(None, 47), (8, 48)],
    [(7, None), (8, 48)],
    [(7,), (8, 48)],
    [(7, 47, 500), (8, 48)],
):
    try:
        draw(invalid)
    except (ValueError, TypeError):
        pass
    else:
        raise AssertionError(
            f"Invalid coordinates accepted: {invalid!r}"
        )

assert isinstance(
    draw([[-180, -90], [180, 90]]),
    folium.Map
)

print("Drawing, tiles, coordinate order and validation OK")