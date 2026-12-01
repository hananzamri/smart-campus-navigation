
import unittest

from backend.min_heap import MinHeap


class TestMinHeap(unittest.TestCase):

    def setUp(self):
        self.heap = MinHeap()

    def test_insert(self):
        self.heap.insert(10)

        self.assertEqual(self.heap.size(), 1)

    def test_extract_min(self):
        self.heap.insert(10)
        self.heap.insert(5)
        self.heap.insert(20)

        self.assertEqual(self.heap.extract_min(), 5)

    def test_extract_in_sorted_order(self):
        numbers = [20, 5, 10, 2, 8]

        for number in numbers:
            self.heap.insert(number)

        extracted = []

        while not self.heap.is_empty():
            extracted.append(self.heap.extract_min())

        self.assertEqual(extracted, [2, 5, 8, 10, 20])

    def test_empty_heap(self):
        self.assertTrue(self.heap.is_empty())

    def test_extract_empty_heap(self):
        with self.assertRaises(IndexError):
            self.heap.extract_min()


if __name__ == "__main__":
    unittest.main()
