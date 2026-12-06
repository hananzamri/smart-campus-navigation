
from backend.bfs import bfs
from backend.dijkstra import dijkstra
from data.campus_graph import build_campus_graph


def calculate_path_distance(graph, path):
    total_distance = 0

    for i in range(len(path) - 1):
        current = graph.get_vertex_index(path[i])
        next_location = graph.get_vertex_index(path[i + 1])

        for neighbor, weight in graph.adjacency_list[current]:
            if neighbor == next_location:
                total_distance += weight
                break

    return total_distance


def main():
    graph = build_campus_graph()

    start = "Main Gate"
    goal = "Dongcheon-gwan (University Library)"

    # Run BFS
    bfs_path = bfs(graph, start, goal)
    bfs_distance = calculate_path_distance(graph, bfs_path)

    # Run Dijkstra
    dijkstra_path, dijkstra_distance = dijkstra(
        graph, start, goal
    )

    print("===== ROUTE COMPARISON =====")
    print("Starting point:", start)
    print("Destination:", goal)

    print("\n===== BFS RESULT =====")
    print("Route:", " -> ".join(bfs_path))
    print("Number of connections:", len(bfs_path) - 1)
    print("Total distance:", bfs_distance, "metres")

    print("\n===== DIJKSTRA RESULT =====")
    print("Route:", " -> ".join(dijkstra_path))
    print("Number of connections:", len(dijkstra_path) - 1)
    print("Total distance:", dijkstra_distance, "metres")

    print("\n===== COMPARISON =====")

    if bfs_distance > dijkstra_distance:
        difference = bfs_distance - dijkstra_distance
        print("Dijkstra found a shorter route.")
        print("Distance saved:", difference, "metres")
    elif bfs_distance == dijkstra_distance:
        print("Both algorithms found routes with equal distances.")
    else:
        print("Unexpected result: BFS route is shorter.")

    print("\nComparison completed successfully!")


if __name__ == "__main__":
    main()
