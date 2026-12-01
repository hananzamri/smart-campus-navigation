
class Graph:
    def __init__(self):
        # Store locations (vertices)
        self.vertices = []

        # Store connections (adjacency list)
        self.adjacency_list = []

    def add_vertex(self, location):
        # Check whether the location already exists
        if location in self.vertices:
            return

        self.vertices.append(location)
        self.adjacency_list.append([])

    def get_vertex_index(self, location):
        # Find the index of a location
        for i in range(len(self.vertices)):
            if self.vertices[i] == location:
                return i

        return -1

    def add_edge(self, location1, location2, distance):
        # Both locations must exist
        index1 = self.get_vertex_index(location1)
        index2 = self.get_vertex_index(location2)

        if index1 == -1 or index2 == -1:
            raise ValueError("Location does not exist")

        if distance <= 0:
            raise ValueError("Distance must be positive")

        # Add connection in both directions
        self.adjacency_list[index1].append((index2, distance))
        self.adjacency_list[index2].append((index1, distance))

    def get_neighbors(self, location):
        index = self.get_vertex_index(location)

        if index == -1:
            return []

        neighbors = []

        for neighbor_index, distance in self.adjacency_list[index]:
            neighbors.append(
                (self.vertices[neighbor_index], distance)
            )

        return neighbors
