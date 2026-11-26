import unittest
import math
import circle
import square
import rectangle
import triangle

class RectangleTests(unittest.TestCase):

    def test_stings(self):
        with self.assertRaises(TypeError):
            rectangle.area("10", "4")

    def test_area(self):
        self.assertEqual(rectangle.area(2.5, 4),10)

    def test_perimeter(self):
        self.assertEqual(rectangle.perimeter(3, 5), 16)

    def test_zero(self):
        self.assertEqual(rectangle.area(0, 5), 0)
        self.assertEqual(rectangle.perimeter(0, 5), 10)
    def test_negative(self):
        self.assertEqual(rectangle.area(-3, 5), -15)
        self.assertEqual(rectangle.perimeter(-3, 5), 4)

    def test_large(self):
        a = 1_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000
        expected1 = 1_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000   
        expected2 = 4_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000
        self.assertEqual(rectangle.area(a, a), expected1)
        self.assertEqual(rectangle.perimeter(a, a), expected2)

class CircleTests(unittest.TestCase):
    def test_stings(self):
        with self.assertRaises(TypeError):
            circle.area("10", "4")

    def test_area(self):
        self.assertAlmostEqual(circle.area(2.5), 19.63495408)

    def test_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(3), 18.84955592)

    def test_zero(self):
        self.assertEqual(circle.area(0), 0)
        self.assertEqual(circle.perimeter(0), 0)

    def test_negative(self):
        self.assertAlmostEqual(circle.area(-2), 12.56637061)
        self.assertAlmostEqual(circle.perimeter(-2), -12.56637061)

    def test_large(self):
        r = 1e50
        self.assertTrue(math.isclose(circle.area(r), 3.141592653589793e+100))
        self.assertTrue(math.isclose(circle.perimeter(r), 6.2831853071795865e+50))


class SquareTests(unittest.TestCase):
    def test_area(self):
        self.assertEqual(square.area(2.5), 6.25)
    def test_perimeter(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_stings(self):
        with self.assertRaises(TypeError):
            square.perimeter("10000", "1")

    def test_zero(self):
        self.assertEqual(square.area(0), 0)
        self.assertEqual(square.perimeter(0), 0)

    def test_negative(self):
        self.assertEqual(square.area(-4), 16)
        self.assertEqual(square.perimeter(-4), -16)

    def test_large(self):
        a = 1_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000
        expected1 = 1_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000
        expected2 = 4_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000
        self.assertEqual(square.area(a), expected1)
        self.assertEqual(square.perimeter(a), expected2)


class TriangleTests(unittest.TestCase):
    def test_stings(self):
        with self.assertRaises(TypeError):
            triangle.perimeter("1", "2", 1293)

    def test_area(self):
        self.assertEqual(triangle.area(3, 5), 7.5)

    def test_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_zero(self):
        self.assertEqual(triangle.area(0, 5), 0)
        self.assertEqual(triangle.perimeter(0, 0, 0), 0)

    def test_negative(self):
        self.assertEqual(triangle.area(-4, 6), -12)
        self.assertEqual(triangle.perimeter(-3, 4, 5), 6)

    def test_large(self):
        a = 1_00000_00000_00000_00000_00000_00000_00000_00000_00000_00000
        expected1 = 5_00000_00000_00000_00000_00000_00000_00000_00000_00000_00000_00000_00000_00000_00000_00000_00000_00000_00000_00000_0000
        expected2 = 3_00000_00000_00000_00000_00000_00000_00000_00000_00000_00000
        self.assertTrue(math.isclose(triangle.area(a, a), expected1))
        self.assertEqual(triangle.perimeter(a, a, a), expected2)


if __name__ == "__main__":
    unittest.main()