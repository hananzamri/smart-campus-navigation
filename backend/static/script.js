// Get HTML elements

const startSelect = document.getElementById("start");
const goalSelect = document.getElementById("goal");
const routeForm = document.getElementById("route-form");
const errorMessage = document.getElementById("error-message");
const resetButton = document.getElementById("reset-route");
const campusMap = document.getElementById("campus-map");
const routeOverlay = document.getElementById("route-overlay");
const findButton = document.getElementById("find-route");

// Load campus location from backend
async function loadLocations() {
    try {
        const response = await fetch("/locations");
        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error("Failed to load campus locations.");
        }

        for (const location of data.locations) {
            const startOption = document.createElement("option");
            startOption.value = location;
            startOption.textContent = location;
            startSelect.appendChild(startOption);

            const goalOption = document.createElement("option");
            goalOption.value = location;
            goalOption.textContent = location;
            goalSelect.appendChild(goalOption);
        }
    } catch (error) {
        errorMessage.textContent = error.message;
    }
}

// Initialize application
loadLocations();

// Request route from backend
async function findRoute(event) {
    event.preventDefault();

    errorMessage.textContent = "";
    clearResults();
    const start = startSelect.value;
    const goal = goalSelect.value;

    const algorithm = document.querySelector(
        'input[name="algorithm"]:checked'
    ).value;

    findButton.disabled = true;
    resetButton.disabled = true;
    findButton.textContent = "Finding Route...";
    
    try {
        const response = await fetch("/route", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                start: start,
                goal: goal,
                algorithm: algorithm
            })
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(data.error || "Failed to find route.");
        }

        displayResults(data);
        drawRoute(data.path);

    } catch (error) {
        errorMessage.textContent = error.message;
    } finally {
        findButton.disabled = false;
        resetButton.disabled = false;
        findButton.textContent = "Find Route";
    }
}

// Form event listener
routeForm.addEventListener("submit", findRoute);

// Display route results
function displayResults(data) {
    document.getElementById("result-algorithm").textContent =
        data.algorithm === "bfs" ? "BFS" : "Dijkstra";
    document.getElementById("result-distance").textContent =
        data.distance + " m";
    document.getElementById("result-time").textContent =
        data.execution_time_ms + " ms";
    document.getElementById("result-connections").textContent =
        data.path.length - 1;
    
    // Display route path
    const resultPath = document.getElementById("result-path");
    resultPath.innerHTML = "";
    for (const location of data.path) {
        const listItem = document.createElement("li");
        listItem.textContent = location;
        resultPath.appendChild(listItem);
    }
}

// Draw the calculated route on the campus map
function drawRoute(path) {
    // Clear previous route
    routeOverlay.innerHTML = "";

    // Get original image dimensions
    const width = campusMap.naturalWidth;
    const height = campusMap.naturalHeight;

    if (width === 0 || height === 0) {
        errorMessage.textContent = "Campus map has not loaded.";
        return;
    }

    // Set SVG coordinate system
    routeOverlay.setAttribute(
        "viewBox", `0 0 ${width} ${height}`
    );

    const points = [];

    // Convert percentage coordinates to SVG coordinates
    for (const location of path) {
        const coordinate = CAMPUS_COORDINATES[location];

        if (!coordinate) {
            errorMessage.textContent =
                "Map coordinates unavailable for " + location;
            return;
        }

        points.push({
            x: coordinate.x / 100 * width,
            y: coordinate.y / 100 * height
        });
    }

    if (points.length === 0) {
        return;
    }

    // Create route line
    const polyline = document.createElementNS(
        "http://www.w3.org/2000/svg", "polyline"
    );

    polyline.setAttribute(
        "points",
        points.map(point => `${point.x},${point.y}`).join(" ")
    );

    polyline.setAttribute("fill", "none");
    polyline.setAttribute("stroke", "#2879cc");
    polyline.setAttribute("stroke-width", "5");
    polyline.setAttribute("stroke-linecap", "round");
    polyline.setAttribute("stroke-linejoin", "round");

    routeOverlay.appendChild(polyline);

    // Draw location markers
    for (let i = 0; i < points.length; i++) {
        const point = points[i];

        const circle = document.createElementNS(
            "http://www.w3.org/2000/svg", "circle"
        );

        circle.setAttribute("cx", point.x);
        circle.setAttribute("cy", point.y);
        circle.setAttribute("stroke", "white");
        circle.setAttribute("stroke-width", "2");

        if (i === 0) {
            circle.setAttribute("fill", "#26965b");
            circle.setAttribute("r", "10");
        } else if (i === points.length - 1) {
            circle.setAttribute("fill", "#c22e43");
            circle.setAttribute("r", "10");
        } else {
            circle.setAttribute("fill", "#2879cc");
            circle.setAttribute("r", "5");
        }

        routeOverlay.appendChild(circle);
    }
}

// Clear route results and visualization
function clearResults() {
    document.getElementById("result-algorithm").textContent = "-";
    document.getElementById("result-distance").textContent = "-";
    document.getElementById("result-time").textContent = "-";
    document.getElementById("result-connections").textContent = "-";

    document.getElementById("result-path").innerHTML = "";
    routeOverlay.innerHTML = "";
}

// Reset application
function resetRoute() {
    routeForm.reset();
    errorMessage.textContent = "";
    clearResults();
}

// Reset button event listener
resetButton.addEventListener("click", resetRoute);