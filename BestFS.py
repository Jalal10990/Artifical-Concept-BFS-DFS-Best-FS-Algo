import heapq   # for priority queue (min-heap)

def best_first_search(graph, start, goal, heuristic):
    # Priority Queue stores (heuristic_value, node)
    pq = []
    heapq.heappush(pq, (heuristic[start], start))

    visited = set()
    parent = {start: None}
    order = []

    while pq:
        # Take node with smallest heuristic value
        _, node = heapq.heappop(pq)
        order.append(node)

        # Goal found → build and return path
        if node == goal:
            path = []
            while node is not None:
                path.append(node)
                node = parent[node]
            path.reverse()
            return order, path

        visited.add(node)

        # Visit all neighbors
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                parent[neighbor] = node
                heapq.heappush(pq, (heuristic[neighbor], neighbor))

    # If goal not found
    return order, []

# Example graph (Adjacency List)
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

# Example heuristic values (smaller = closer to goal)
heuristic = {
    'A': 6,
    'B': 4,
    'C': 5,
    'D': 3,
    'E': 2,
    'F': 0
}

# Run Best-First Search
order, path = best_first_search(graph, 'A', 'F', heuristic)

print("Visited Order:", order)
print("Path from A to F:", path)
