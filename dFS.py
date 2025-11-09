def dfs(graph, start, goal=None):
    visited = set()          # Keep track of visited nodes
    stack = [start]          # Stack for DFS (LIFO)
    parent = {start: None}   # To rebuild path later
    order = []               # Store visit order

    visited.add(start)

    while stack:
        node = stack.pop()   # Get the top node from stack
        order.append(node)   # Add it to visit order

        # If goal found, rebuild the path and return
        if goal is not None and node == goal:
            path = []
            while node is not None:
                path.append(node)
                node = parent[node]
            path.reverse()   # Reverse to get start → goal
            return order, path

        # Add all unvisited neighbors to stack
        for neighbor in reversed(graph.get(node, [])):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = node
                stack.append(neighbor)

    # If goal not found, return order and empty path
    return order, []

# Example graph
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

# Run DFS
order, path = dfs(graph, 'A', goal='F')
print("DFS Visit Order:", order)
print("Path from A to F:", path)

# Only traversal without goal
order_only, _ = dfs(graph, 'A')
print("DFS Visit Order (No Goal):", order_only)
