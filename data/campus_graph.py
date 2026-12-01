
from backend.graph import Graph

from data.campus_locations import CAMPUS_LOCATIONS
from data.campus_edges import CAMPUS_EDGES
from data.campus_distances import CAMPUS_DISTANCES


def build_campus_graph():
    """
    Build the weighted Sejong University campus graph.

    Vertices: 32 campus locations
    Edges: 43 candidate walking connections
    Weights: estimated walking distances in metres
    """

    campus = Graph()

    # Step 1: Add all campus locations
    for location_id, location_name in CAMPUS_LOCATIONS:
        campus.add_vertex(location_name)

    # Step 2: Add walking connections with distances
    for location_a, location_b in CAMPUS_EDGES:

        distance = CAMPUS_DISTANCES[(location_a, location_b)]

        campus.add_edge(
            location_a,
            location_b,
            distance
        )

    return campus


if __name__ == "__main__":

    campus = build_campus_graph()

    print("========== SEJONG CAMPUS GRAPH ==========")
    print("Total locations:", len(campus.vertices))
    print("Graph created successfully!")
