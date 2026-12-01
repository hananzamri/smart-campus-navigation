
# Smart Campus Navigation System
## Backend API Documentation

### Base URL
http://127.0.0.1:5000

---

## 1. Get All Campus Locations

**Endpoint:** `/locations`

**Method:** GET

**Description:** Returns all 32 campus locations available in the navigation system.

### Example Request
GET http://127.0.0.1:5000/locations

### Example Response
{
  "success": true,
  "locations": [
    "Jiphyeon-gwan",
    "Daeyang Hall",
    "Mozart Hall",
    "Kimwon-gwan"
  ]
}

Note: The actual response contains all 32 locations.

---

## 2. Calculate a Route

**Endpoint:** `/route`

**Method:** POST

**Content-Type:** application/json

**Description:** Calculates a route between two campus locations using BFS or Dijkstra.

### Request Parameters

| Parameter | Type | Description |
|---|---|---|
| start | String | Starting location |
| goal | String | Destination |
| algorithm | String | bfs or dijkstra |

### Example Request

{
  "start": "Main Gate",
  "goal": "Dongcheon-gwan (University Library)",
  "algorithm": "dijkstra"
}

### Example Success Response

{
  "success": true,
  "algorithm": "dijkstra",
  "path": [
    "Main Gate",
    "Daeyang Hall",
    "Mozart Hall",
    "Jingwan Hall",
    "Yulgok-gwan",
    "Dongcheon-gwan (University Library)"
  ],
  "distance": 250,
  "execution_time_ms": 0.05
}

Note: The path, distance and execution time above are illustrative. Actual results are calculated by the backend.

---

## 3. Available Algorithms

### BFS (Breadth-First Search)
- Uses a custom Queue.
- Finds a route with the fewest connections.
- Does not prioritise walking distance.

### Dijkstra's Algorithm
- Uses a custom Min-Heap.
- Finds the route with the shortest total walking distance.
- Uses edge weights measured in metres.

---

## 4. Error Responses

### Invalid Starting Location or Destination
HTTP Status: 400

{
  "success": false,
  "error": "Destination does not exist"
}

### Invalid Algorithm
HTTP Status: 400

{
  "success": false,
  "error": "Algorithm must be bfs or dijkstra"
}

### No Route Found
HTTP Status: 404

{
  "success": false,
  "error": "No route found between the selected locations"
}

---

## 5. Frontend Integration Notes

- Start the Flask backend before using the frontend.
- Retrieve location options using GET `/locations`.
- Send route requests using POST `/route`.
- Use the returned `path` to highlight the route on the campus map.
- Display `distance` in metres.
- Display `execution_time_ms` in milliseconds.
- The backend runs locally on port 5000 by default.
