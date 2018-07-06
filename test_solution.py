import unittest

from solution import combinations


class ExampleTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(combinations([1, 2, 3], 2), [[1, 2], [1, 3], [2, 3]])

    def test_case_2(self):
        self.assertEqual(combinations([], 0), [[]])
        self.assertEqual(combinations([1], 2), [])


if __name__ == "__main__":
    unittest.main()
