import unittest
import cartons
from unittest.mock import patch


class TestDuck(unittest.TestCase):

    def test_duck(self):
        with patch("builtins.print") as p:
            cartons.duck()

        self.assertEqual(p.call_count, 4)
        self.assertEqual(p.call_args_list[0].args[0].strip(), "__")

    def test_duck_bow(self):
        with patch("builtins.print") as p:
            cartons.duck(bow=True)

        self.assertEqual(p.call_count, 4)
        self.assertEqual(p.call_args_list[0].args[0].strip(), "><")


if __name__ == "__main__":
    unittest.main()