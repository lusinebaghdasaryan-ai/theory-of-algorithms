def dijkstra(graph, start):
    dist = {}
    for node in graph:
        dist[node] = float("inf")
    dist[start] = 0

    visited = set()

    while len(visited) < len(graph):
        current_node = None
        min_dist = float("inf")

        for node in graph:
            if node not in visited and dist[node] < min_dist:
                min_dist = dist[node]
                current_node = node

        if current_node is None:
            break

        visited.add(current_node)

        for neighbor, weight in graph.get(current_node, []):
            if neighbor not in visited:
                new_dist = dist[current_node] + weight
                if new_dist < dist[neighbor]:
                    dist[neighbor] = new_dist

    return dist


weighted_graph = {
    0: [(1, 4), (2, 1)],
    1: [(3, 1)],
    2: [(1, 2), (3, 5)],
    3: [],
}

print("Shortest distances from 0:", dijkstra(weighted_graph, 0))
