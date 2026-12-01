
from backend.min_heap import MinHeap


def dijkstra(graph, start, goal):
    # Check whether locations exist
    if graph.get_vertex_index(start) == -1:
        raise ValueError("Starting location does not exist")

    if graph.get_vertex_index(goal) == -1:
        raise ValueError("Destination does not exist")

    vertex_count = len(graph.vertices)

    # Initialize distances and previous locations
    distances = [float('inf')] * vertex_count
    previous = [-1] * vertex_count

    start_index = graph.get_vertex_index(start)
    goal_index = graph.get_vertex_index(goal)

    distances[start_index] = 0

    # Create Min-Heap
    priority_queue = MinHeap()
    priority_queue.insert((0, start_index))

    while not priority_queue.is_empty():

        # Get location with smallest distance
        current_distance, current = priority_queue.extract_min()

        # Ignore outdated heap entries
        if current_distance > distances[current]:
            continue

        # Destination reached
        if current == goal_index:
            break

        # Explore neighbours
        for neighbor, weight in graph.adjacency_list[current]:

            new_distance = current_distance + weight

            # Found a shorter route
            if new_distance < distances[neighbor]:

                distances[neighbor] = new_distance
                previous[neighbor] = current

                priority_queue.insert(
                    (new_distance, neighbor)
                )

    # Check whether destination is reachable
    if distances[goal_index] == float('inf'):
        return [], float('inf')

    # Reconstruct route
    path = []
    current = goal_index

    while current != -1:
        path.append(graph.vertices[current])
        current = previous[current]

    path.reverse()

    return path, distances[goal_index]
