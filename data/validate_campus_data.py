from data.campus_locations import CAMPUS_LOCATIONS
from data.campus_edges import CAMPUS_EDGES
from data.campus_distances import CAMPUS_DISTANCES


def normalize_edge(a, b):
    """Treat an undirected connection as one unique edge."""
    return frozenset((a, b))


def validate_campus_data():

    locations = {name for _, name in CAMPUS_LOCATIONS}

    edge_set = {
        normalize_edge(a, b)
        for a, b in CAMPUS_EDGES
    }

    distance_set = {
        normalize_edge(a, b)
        for a, b in CAMPUS_DISTANCES
    }

    invalid_locations = [
        (a, b)
        for a, b in CAMPUS_EDGES
        if a not in locations or b not in locations
    ]

    missing_distances = edge_set - distance_set
    extra_distances = distance_set - edge_set

    invalid_distances = [
        (edge, distance)
        for edge, distance in CAMPUS_DISTANCES.items()
        if not isinstance(distance, (int, float))
        or isinstance(distance, bool)
        or distance <= 0
    ]

    print("========== CAMPUS DATA VALIDATION ==========")
    print("Total locations:", len(locations))
    print("Total candidate edges:", len(CAMPUS_EDGES))
    print("Unique edges:", len(edge_set))
    print("Total distances:", len(CAMPUS_DISTANCES))
    print("Invalid locations:", invalid_locations)
    print("Missing distances:", list(missing_distances))
    print("Extra distances:", list(extra_distances))
    print("Invalid distances:", invalid_distances)

    if (
        len(locations) == 32
        and len(edge_set) == 43
        and len(CAMPUS_EDGES) == len(edge_set)
        and not invalid_locations
        and not missing_distances
        and not extra_distances
        and not invalid_distances
    ):
        print("\nRESULT: ALL CHECKS PASSED")
    else:
        print("\nRESULT: VALIDATION FAILED")


if __name__ == "__main__":
    validate_campus_data()
