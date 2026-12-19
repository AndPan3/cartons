import unittest

from cartons import draw
from support import POINTS, RoutingCase


INVALID = (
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
)


class DrawTests(RoutingCase):
    def test_defaults_and_coordinate_order(self):
        points = list(POINTS)
        result = draw(points)
        self.check_map(result, POINTS, "blue", 5, "tile.mierune.co.jp")
        self.assertEqual(points, POINTS)
        self.send.assert_not_called()

    def test_custom_style_and_boundary_values(self):
        points = [[-180, -90], [180, 90]]
        tiles = "https://tiles.invalid/{z}/{x}/{y}.png"
        result = draw(points, color="red", weight=10, tiles=tiles, attribution="Test")
        self.check_map(result, points, "red", 10, tiles)

    def test_invalid_coordinates(self):
        for points in INVALID:
            with self.subTest(points=points), self.assertRaises(ValueError):
                draw(points)
        self.send.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
