# Algorithm Performance Comparison

## Experimental Setup

- Campus locations: 32
- Unique route combinations: 1,024
- Repetitions: 20
- Total calculations per algorithm: 20,480

## Results

| Measurement | BFS | Dijkstra |
|---|---:|---:|
| Total execution time | 88.6091 ms | 218.4684 ms |
| Average execution time | 0.004327 ms | 0.010667 ms |

## Analysis

BFS was approximately 2.47 times faster than Dijkstra in this benchmark.

BFS uses a Queue to explore neighbouring locations and finds routes with the fewest connections. Dijkstra uses a Min-Heap to manage locations according to their accumulated distances and finds routes with the shortest total distance.

Although BFS demonstrated lower execution time, Dijkstra is more suitable when the objective is to find the shortest walking distance.

## Conclusion

The choice of algorithm depends on the navigation requirements rather than execution speed alone.

Note: These measurements represent one benchmark run on the development computer. Execution times may vary depending on hardware and system conditions.
