import unittest

from solid.distanza import distanza


class DistanzaTest(unittest.TestCase):
    def test_values(self):
        self.assertEqual(distanza((0, 0), (3, 4)), 5.0)
        self.assertEqual(distanza((1, 2, 3), (1, 2, 3)), 0.0)
        self.assertIsInstance(distanza((0, 0), (3, 4)), float)

    def test_different_lengths(self):
        with self.assertRaises(ValueError):
            distanza((0, 0), (0, 0, 1))


if __name__ == "__main__":
    unittest.main()
