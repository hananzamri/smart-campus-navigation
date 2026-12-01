
from backend.queue import Queue


def bfs(graph, start, goal):
    # Check whether start and goal exist
    if graph.get_vertex_index(start) == -1:
        raise ValueError("Starting location does not exist")

    if graph.get_vertex_index(goal) == -1:
        raise ValueError("Destination does not exist")

    # Create queue and visited list
    queue = Queue()
    visited = [False] * len(graph.vertices)

    # Store the previous location for route reconstruction
    previous = [-1] * len(graph.vertices)

    start_index = graph.get_vertex_index(start)
    goal_index = graph.get_vertex_index(goal)

    # Start BFS
    queue.enqueue(start_index)
    visited[start_index] = True

    while not queue.is_empty():
        current = queue.dequeue()

        # Destination found
        if current == goal_index:
            break

        # Explore neighbouring locations
        for neighbor_index, distance in graph.adjacency_list[current]:

            if not visited[neighbor_index]:
                visited[neighbor_index] = True
                previous[neighbor_index] = current
                queue.enqueue(neighbor_index)

    # Check whether destination was reached
    if not visited[goal_index]:
        return []

    # Reconstruct route
    path = []
    current = goal_index

    while current != -1:
        path.append(graph.vertices[current])
        current = previous[current]

    path.reverse()

    return path
