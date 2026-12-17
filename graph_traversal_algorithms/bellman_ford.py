from math import inf


def bellman_ford(graph: dict, start: str) -> dict:
    distance = {node: inf for node in graph}
    distance[start] = 0

    for _ in range(len(graph) - 1):
        changed = False

        for node, neighbors in graph.items():
            for neighbor, weight in neighbors.items():
                candidate = distance[node] + weight

                if candidate < distance[neighbor]:
                    distance[neighbor] = candidate
                    changed = True

        if not changed:
            return distance

    for node, neighbors in graph.items():
        for neighbor, weight in neighbors.items():
            if distance[node] + weight < distance[neighbor]:
                raise ValueError("Negative cycle is reachable from the start.")
    return distance


if __name__ == "__main__":
    graph = {
        "A": {"B": 6, "C": 4, "D": 5},
        "B": {"E": -1},
        "C": {"B": -2, "E": 3},
        "D": {"C": -2, "F": 1},
        "E": {"F": 3},
        "F": {},
    }

    print(bellman_ford(graph, "A"))
