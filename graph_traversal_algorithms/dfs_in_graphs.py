def dfs(graph, start):
    visited = set()
    order = []
    stack = [start]

    while stack:
        vertex = stack.pop()
        if vertex in visited:
            continue

        visited.add(vertex)
        order.append(vertex)

        for neighbor in reversed(graph[vertex]):
            if neighbor not in visited:
                stack.append(neighbor)
    return order


graph = {
    "A": ["B", "D", "E"],
    "B": ["A", "C"],
    "C": ["B", "E", "F"],
    "D": ["A", "E"],
    "E": ["A", "C", "D", "F"],
    "F": ["C", "E"],
}

print(" -> ".join(dfs(graph, "A")))
