from collections import deque

def bfs_shortest_path(graph, start, goal):

    if start == goal:
        return [start]
    
    # visited set to avoid revisiting nodes
    visited = set()

    # parent map to reconstruct path after we find the goal
    parent = {}

    # FIFO queue for BFS, initialize with the start node
    queue = deque([start])

    # mark start as visited
    visited.add(start)

    # standard BFS loop
    while queue:
        node = queue.popleft()   # pop from front (FIFO)

        # if we reach the goal, reconstruct path
        if node == goal:
            path = []
            while node is not None:
                path.append(node)
                node = parent.get(node)  # move to parent
            path.reverse()     # we built path backwards, so reverse it
            return path
        
        # otherwise explore all neighbours
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)        # mark neighbor visited
                parent[neighbor] = node      # record how we reached neighbor
                queue.append(neighbor)       # add to queue for later visit

    # if queue empties and we did not find goal, no path exists
    return []

# Example graph
graph = {
  'A': ['B', 'C'],
  'B': ['A', 'D', 'E'],
  'C': ['A', 'F'],
  'D': ['B', 'G'],
  'E': ['B', 'G'],
  'F': ['C', 'G'],
  'G': ['D', 'E', 'F', 'H'],
  'H': ['G']
}

# Run BFS
print(bfs_shortest_path(graph, 'A', 'H'))
