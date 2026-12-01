
import unittest

from backend.queue import Queue


class TestQueue(unittest.TestCase):

    def setUp(self):
        self.queue = Queue()

    def test_enqueue(self):
        self.queue.enqueue("Library")

        self.assertEqual(self.queue.size(), 1)

    def test_dequeue(self):
        self.queue.enqueue("Library")
        self.queue.enqueue("Main Gate")

        self.assertEqual(self.queue.dequeue(), "Library")
        self.assertEqual(self.queue.dequeue(), "Main Gate")

    def test_first_in_first_out(self):
        self.queue.enqueue(10)
        self.queue.enqueue(20)
        self.queue.enqueue(30)

        self.assertEqual(self.queue.dequeue(), 10)

    def test_empty_queue(self):
        self.assertTrue(self.queue.is_empty())

    def test_dequeue_empty_queue(self):
        with self.assertRaises(IndexError):
            self.queue.dequeue()


if __name__ == "__main__":
    unittest.main()

