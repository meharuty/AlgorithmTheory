from collections import deque


graph = {
    "A": ["B", "D", "E"],
    "B": ["A", "C"],
    "C": ["B", "E", "F"],
    "D": ["A", "E"],
    "E": ["A", "C", "D", "F"],
    "F": ["C", "E"],
}


def bfs(graph: dict[str, list[str]], start: str) -> list[str]:
    queue = deque([start])
    visited = {start}
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


if __name__ == "__main__":
    print("Visiting order:")
    print(" -> ".join(bfs(graph, "A")))
