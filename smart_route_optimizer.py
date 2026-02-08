import heapq
from collections import deque

graph = {
    "Hub": [("A", 4), ("B", 2)],
    "A": [("Hub", 4), ("C", 3), ("D", 2)],
    "B": [("Hub", 2), ("A", 1), ("D", 4)],
    "C": [("A", 3), ("D", 5)],
    "D": [("A", 2), ("B", 4), ("C", 5), ("Customer", 3)],
    "Customer": [("D", 3)]
}
def dijkstra(graph, start):
    pq = [(0, start)]
    distances = {node: float('inf') for node in graph}
    previous = {node: None for node in graph}
    distances[start] = 0

    while pq:
        current_dist, current_node = heapq.heappop(pq)

        if current_dist > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node]:
            distance = current_dist + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node
                heapq.heappush(pq, (distance, neighbor))

    return distances, previous
def get_path(previous, start, end):
    path = []
    current = end

    while current:
        path.append(current)
        current = previous[current]

    path.reverse()
    return path if path[0] == start else []
delivery_queue = deque()


delivery_queue.append("Customer")
def process_deliveries(graph, hub):
    while delivery_queue:
        destination = delivery_queue.popleft()

        distances, previous = dijkstra(graph, hub)
        path = get_path(previous, hub, destination)

        print("\nDelivery Assigned")
        print("Destination:", destination)
        print("Shortest Distance:", distances[destination])
        print("Optimal Path:", " -> ".join(path))
process_deliveries(graph, "Hub")
