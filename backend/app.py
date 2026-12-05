
from flask import Flask, request, jsonify, render_template
from time import perf_counter

from data.campus_graph import build_campus_graph
from backend.bfs import bfs
from backend.dijkstra import dijkstra


app = Flask(__name__)


# Load the real Sejong University campus graph
campus = build_campus_graph()

# Serve frontend homepage
@app.route("/")
def home():
    return render_template("index.html")

# Get all campus locations
@app.route("/locations", methods=["GET"])
def get_locations():
    return jsonify({
        "success": True,
        "locations": campus.vertices
    })


# Calculate a route

@app.route("/route", methods=["POST"])
def find_route():
    data = request.get_json(silent=True)

    # Check whether the request contains a JSON object
    if not isinstance(data, dict):
        return jsonify({
            "success": False,
            "error": "Invalid JSON request"
        }), 400

    start = data.get("start")
    goal = data.get("goal")
    algorithm = data.get("algorithm", "dijkstra")

    # Check required fields
    if not isinstance(start, str) or not start.strip():
        return jsonify({
            "success": False,
            "error": "A valid starting location is required"
        }), 400

    if not isinstance(goal, str) or not goal.strip():
        return jsonify({
            "success": False,
            "error": "A valid destination is required"
        }), 400

    # Check algorithm name
    if algorithm not in ["bfs", "dijkstra"]:
        return jsonify({
            "success": False,
            "error": "Algorithm must be bfs or dijkstra"
        }), 400

    start_time = perf_counter()

    try:
        if algorithm == "bfs":
            path = bfs(campus, start, goal)

            distance = 0

            for i in range(len(path) - 1):
                current = campus.get_vertex_index(path[i])
                next_location = campus.get_vertex_index(path[i + 1])

                for neighbor, weight in campus.adjacency_list[current]:
                    if neighbor == next_location:
                        distance += weight
                        break

        else:
            path, distance = dijkstra(campus, start, goal)

    except ValueError as error:
        return jsonify({
            "success": False,
            "error": str(error)
        }), 400

    execution_time = (perf_counter() - start_time) * 1000

    # Handle locations that exist but have no connecting route
    if not path:
        return jsonify({
            "success": False,
            "error": "No route found between the selected locations"
        }), 404

    return jsonify({
        "success": True,
        "algorithm": algorithm,
        "path": path,
        "distance": distance,
        "execution_time_ms": round(execution_time, 4)
    })



if __name__ == "__main__":
    app.run(debug=True, port=5000)
