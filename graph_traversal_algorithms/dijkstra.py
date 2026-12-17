from math import inf


def dijkstra(graph, start):
    for neighbors in graph:
        for neighbor, weight in neighbors:
            if weight < 0:
                raise ValueError("Dijkstra weights ≥ 0")

    distance = [inf] * len(graph)
    distance[start] = 0
    remaining = set(range(len(graph)))

    while remaining:
        node = min(remaining, key=lambda v: distance[v])
        if distance[node] == inf:
            break
        remaining.remove(node)

        for neighbor, weight in graph[node]:
            via_node = distance[node] + weight
            distance[neighbor] = min(distance[neighbor], via_node)

    return distance
