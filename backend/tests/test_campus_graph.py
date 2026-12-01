
import unittest
from backend.bfs import bfs
from data.campus_graph import build_campus_graph
from data.campus_edges import CAMPUS_EDGES
from backend.dijkstra import dijkstra


class TestCampusGraph(unittest.TestCase):

    def setUp(self):
        self.graph = build_campus_graph()

    def test_all_locations_loaded(self):
        self.assertEqual(len(self.graph.vertices), 32)

    def test_all_connections_loaded(self):
        total_edges = sum(
            len(neighbors)
            for neighbors in self.graph.adjacency_list
        )

        # Each undirected edge appears twice
        self.assertEqual(total_edges, len(CAMPUS_EDGES) * 2)

    def test_connections_are_bidirectional(self):
        for location_a, location_b in CAMPUS_EDGES:
            index_a = self.graph.get_vertex_index(location_a)
            index_b = self.graph.get_vertex_index(location_b)

            neighbors_a = self.graph.adjacency_list[index_a]
            neighbors_b = self.graph.adjacency_list[index_b]

            self.assertTrue(
                any(vertex == index_b for vertex, _ in neighbors_a)
            )

            self.assertTrue(
                any(vertex == index_a for vertex, _ in neighbors_b)
            )

    def test_all_distances_are_positive(self):
        for neighbors in self.graph.adjacency_list:
            for _, distance in neighbors:
                self.assertGreater(distance, 0)
                
    def test_all_locations_are_reachable(self):
        for start in self.graph.vertices:
            for goal in self.graph.vertices:
                path = bfs(self.graph, start, goal)

                self.assertTrue(
                    path,
                    f"No route found from {start} to {goal}"
                )
                
    def test_bfs_finds_campus_route(self):
        path = bfs(
            self.graph,
            "Main Gate",
            "Dongcheon-gwan (University Library)"
        )

        self.assertEqual(path[0], "Main Gate")
        self.assertEqual(
            path[-1],
            "Dongcheon-gwan (University Library)"
        )
        self.assertGreater(len(path), 1)
        
    def test_dijkstra_finds_campus_route(self):
        path, distance = dijkstra(
            self.graph,
            "Main Gate",
            "Dongcheon-gwan (University Library)"
        )

        self.assertEqual(path[0], "Main Gate")
        self.assertEqual(
            path[-1],
            "Dongcheon-gwan (University Library)"
        )
        self.assertGreater(distance, 0)


    def test_dijkstra_returns_shortest_distance(self):
        path, distance = dijkstra(
            self.graph,
            "Main Gate",
            "Student Center"
        )

        self.assertEqual(
            path,
            ["Main Gate", "Student Center"]
        )
        self.assertEqual(distance, 40)

if __name__ == "__main__":
    unittest.main()
