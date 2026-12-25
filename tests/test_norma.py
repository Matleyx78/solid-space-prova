import unittest

from solid.norma import norma


class NormaTest(unittest.TestCase):
    def test_values(self):
        for vector, expected in (((3, 4), 5.0), ((0, 0, 0), 0.0)):
            with self.subTest(vector=vector):
                result = norma(vector)
                self.assertEqual(result, expected)
                self.assertIsInstance(result, float)

    def test_empty_vector(self):
        with self.assertRaises(ValueError):
            norma(())


if __name__ == "__main__":
    unittest.main()
