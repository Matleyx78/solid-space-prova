import unittest

from solid.prodotto import scalare


class ScalareTest(unittest.TestCase):
    def test_values(self):
        self.assertEqual(scalare((1, 2, 3), (4, 5, 6)), 32)
        self.assertEqual(scalare((1, 0), (0, 1)), 0)

    def test_different_lengths(self):
        with self.assertRaises(ValueError):
            scalare((1, 2), (1, 2, 3))


if __name__ == "__main__":
    unittest.main()
