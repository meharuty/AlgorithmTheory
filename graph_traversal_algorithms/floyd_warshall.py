from math import inf


def floyd_warshall(graph: dict[str, dict[str, int]]):
    dist = {}
    for start in graph:
        dist[start] = {end: graph[start].get(end, inf) for end in graph}
        dist[start][start] = min(0, dist[start][start])

    for middle in graph:
        for start in graph:
            for end in graph:
                via_middle = dist[start][middle] + dist[middle][end]
                dist[start][end] = min(dist[start][end], via_middle)

    for node in graph:
        if dist[node][node] < 0:
            raise ValueError("The graph contains a negative cycle.")
    return dist


if __name__ == "__main__":
    graph = {
        "A": {"B": 2, "D": 3},
        "B": {"A": 3, "C": 2},
        "C": {"D": 4},
        "D": {"A": -2, "B": 6},
    }

    for start, distances in floyd_warshall(graph).items():
        print(start, distances)
