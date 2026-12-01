
from time import perf_counter

from backend.bfs import bfs
from backend.dijkstra import dijkstra
from data.campus_graph import build_campus_graph


def benchmark_bfs(graph, route_pairs, repetitions):
    start_time = perf_counter()

    for _ in range(repetitions):
        for start, goal in route_pairs:
            bfs(graph, start, goal)

    return (perf_counter() - start_time) * 1000


def benchmark_dijkstra(graph, route_pairs, repetitions):
    start_time = perf_counter()

    for _ in range(repetitions):
        for start, goal in route_pairs:
            dijkstra(graph, start, goal)

    return (perf_counter() - start_time) * 1000


def main():
    # Build campus graph outside the benchmark
    graph = build_campus_graph()

    locations = graph.vertices

    # Generate every possible start-destination pair
    route_pairs = [
        (start, goal)
        for start in locations
        for goal in locations
    ]

    repetitions = 20
    total_queries = len(route_pairs) * repetitions

    print("===== ALGORITHM PERFORMANCE COMPARISON =====")
    print("Campus locations:", len(locations))
    print("Unique route combinations:", len(route_pairs))
    print("Repetitions:", repetitions)
    print("Total calculations per algorithm:", total_queries)

    # Benchmark BFS
    bfs_time = benchmark_bfs(
        graph, route_pairs, repetitions
    )

    # Benchmark Dijkstra
    dijkstra_time = benchmark_dijkstra(
        graph, route_pairs, repetitions
    )

    # Calculate average execution time
    bfs_average = bfs_time / total_queries
    dijkstra_average = dijkstra_time / total_queries

    print("\n===== RESULTS =====")

    print(f"BFS total time: {bfs_time:.4f} ms")
    print(f"BFS average time: {bfs_average:.6f} ms")

    print(f"\nDijkstra total time: {dijkstra_time:.4f} ms")
    print(f"Dijkstra average time: {dijkstra_average:.6f} ms")

    print("\n===== COMPARISON =====")

    if bfs_time < dijkstra_time:
        print("BFS was faster in this benchmark.")
    elif dijkstra_time < bfs_time:
        print("Dijkstra was faster in this benchmark.")
    else:
        print("Both algorithms had equal measured times.")

    difference = abs(bfs_time - dijkstra_time)

    print(f"Total time difference: {difference:.4f} ms")

    print("\nBenchmark completed successfully!")


if __name__ == "__main__":
    main()
