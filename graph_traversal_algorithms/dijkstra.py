from math import inf


def dijkstra(graph: dict, start: str):
    distance = {node: inf for node in graph}

    for neighbors in graph.values():
        for neighbor, weight in neighbors.items():
            if weight < 0:
                raise ValueError("Weight must be non-negative")
            distance[neighbor] = inf

    if start not in distance:
        raise ValueError("Start not found")

    distance[start] = 0
    remaining = set(distance)

    while remaining:
        node = min(remaining, key=lambda v: distance[v])
        if distance[node] == inf:
            break

        remaining.remove(node)

        for neighbor, weight in graph.get(node, {}).items():
            via_node = distance[node] + weight

            if via_node < distance[neighbor]:
                distance[neighbor] = via_node
    return distance


if __name__ == "__main__":
    graph = {
        "A": {"B": 6, "C": 2},
        "B": {"D": 2},
        "C": {"B": 1, "D": 7, "E": 12},
        "D": {"E": 3},
        "E": {},
    }

    print(dijkstra(graph, "A"))
