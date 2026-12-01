
import unittest

from backend.graph import Graph
from backend.dijkstra import dijkstra


class TestDijkstra(unittest.TestCase):

    def setUp(self):
        self.graph = Graph()

        locations = [
            "Library",
            "Main Gate",
            "Student Center",
            "Engineering Building",
            "Hospital"
        ]

        for location in locations:
            self.graph.add_vertex(location)

        self.graph.add_edge("Library", "Main Gate", 100)
        self.graph.add_edge("Library", "Student Center", 150)
        self.graph.add_edge("Main Gate", "Engineering Building", 200)
        self.graph.add_edge("Student Center", "Engineering Building", 50)

    def test_finds_shortest_distance(self):
        path, distance = dijkstra(
            self.graph,
            "Library",
            "Engineering Building"
        )

        self.assertEqual(
            path,
            ["Library", "Student Center", "Engineering Building"]
        )
        self.assertEqual(distance, 200)

    def test_same_start_and_goal(self):
        path, distance = dijkstra(
            self.graph,
            "Library",
            "Library"
        )

        self.assertEqual(path, ["Library"])
        self.assertEqual(distance, 0)

    def test_invalid_start(self):
        with self.assertRaises(ValueError):
            dijkstra(self.graph, "Airport", "Library")

    def test_invalid_destination(self):
        with self.assertRaises(ValueError):
            dijkstra(self.graph, "Library", "Airport")

    def test_unreachable_destination(self):
        path, distance = dijkstra(
            self.graph,
            "Library",
            "Hospital"
        )

        self.assertEqual(path, [])
        self.assertEqual(distance, float("inf"))


if __name__ == "__main__":
    unittest.main()
