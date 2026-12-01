
import unittest

from backend.graph import Graph


class TestGraph(unittest.TestCase):

    def setUp(self):
        self.graph = Graph()

    def test_add_vertex(self):
        self.graph.add_vertex("Library")

        self.assertIn("Library", self.graph.vertices)

    def test_duplicate_vertex(self):
        self.graph.add_vertex("Library")
        self.graph.add_vertex("Library")

        self.assertEqual(len(self.graph.vertices), 1)

    def test_add_edge(self):
        self.graph.add_vertex("Library")
        self.graph.add_vertex("Main Gate")

        self.graph.add_edge("Library", "Main Gate", 100)

        self.assertEqual(
            self.graph.get_neighbors("Library"),
            [("Main Gate", 100)]
        )

    def test_edge_is_undirected(self):
        self.graph.add_vertex("Library")
        self.graph.add_vertex("Main Gate")

        self.graph.add_edge("Library", "Main Gate", 100)

        self.assertEqual(
            self.graph.get_neighbors("Main Gate"),
            [("Library", 100)]
        )

    def test_invalid_location(self):
        self.graph.add_vertex("Library")

        with self.assertRaises(ValueError):
            self.graph.add_edge("Library", "Hospital", 100)

    def test_invalid_distance(self):
        self.graph.add_vertex("Library")
        self.graph.add_vertex("Main Gate")

        with self.assertRaises(ValueError):
            self.graph.add_edge("Library", "Main Gate", 0)


if __name__ == "__main__":
    unittest.main()
