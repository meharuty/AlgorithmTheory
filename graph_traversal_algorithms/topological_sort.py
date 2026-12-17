from collections import deque


def topological_sort(graph):
    incoming = dict.fromkeys(graph, 0)
    for neighbors in graph.values():
        for neighbor in neighbors:
            incoming[neighbor] = incoming.get(neighbor, 0) + 1

    queue = deque()
    for node in incoming:
        if incoming[node] == 0:
            queue.append(node)

    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.get(node, []):
            incoming[neighbor] -= 1
            if incoming[neighbor] == 0:
                queue.append(neighbor)

    if len(order) < len(incoming):
        raise ValueError("Գրաֆում ցիկլ կա։")
    return order


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"], "B": ["C", "D", "E"], "C": ["D", "G"],
        "D": ["G", "E", "F"], "E": ["H"], "F": ["H"], "G": ["H"], "H": [],
    }
    print(" → ".join(topological_sort(graph)))
