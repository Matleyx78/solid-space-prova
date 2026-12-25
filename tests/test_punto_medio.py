import sys
import unittest

from solid.punto_medio import punto_medio


class PuntoMedioTest(unittest.TestCase):
    def test_values(self):
        self.assertEqual(punto_medio((0, 0), (2, 4)), (1.0, 2.0))
        self.assertEqual(punto_medio((1,), (2,)), (1.5,))

    def test_tuple_of_floats(self):
        result = punto_medio([0, 0], [2, 4])
        self.assertIsInstance(result, tuple)
        for coordinate in result:
            self.assertIsInstance(coordinate, float)

    def test_no_intermediate_overflow(self):
        largest = sys.float_info.max
        self.assertEqual(punto_medio((largest,), (largest,)), (largest,))
        self.assertEqual(punto_medio((-largest,), (-largest,)), (-largest,))
        self.assertEqual(punto_medio((largest,), (largest / 2,)), (largest * 0.75,))

    def test_smallest_values_are_kept(self):
        smallest = 5e-324
        self.assertEqual(punto_medio((smallest,), (smallest,)), (smallest,))

    def test_different_lengths(self):
        with self.assertRaises(ValueError):
            punto_medio((0, 0), (0, 0, 1))


if __name__ == "__main__":
    unittest.main()
