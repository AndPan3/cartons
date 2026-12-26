import unittest

from support import ATTRIBUTION, POINTS, TILES, RoutingCase

from cartons import draw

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
        self.check_map(result, POINTS, "blue", 5, TILES)
        self.assertEqual(points, POINTS)
        self.send.assert_not_called()

    def test_custom_style_and_boundary_values(self):
        points = [[-180, -90], [180, 90]]
        result = draw(points, color="red", weight=10, tiles=TILES, attribution=ATTRIBUTION)
        self.check_map(result, points, "red", 10, TILES)

    def test_tooltip(self):
        labelled = draw(POINTS, tooltip="Existing path")
        self.assertIn("Existing path", labelled.get_root().render())
        unlabelled = draw(POINTS, tooltip="")
        self.assertNotIn(".bindTooltip(", unlabelled.get_root().render())
        self.send.assert_not_called()

    def test_invalid_coordinates(self):
        for points in INVALID:
            with self.subTest(points=points), self.assertRaises(ValueError):
                draw(points)
        self.send.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
