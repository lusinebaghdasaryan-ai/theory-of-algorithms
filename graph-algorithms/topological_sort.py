def topological_sort(graph):
    visited = set()
    order = []

    def dfs(node):
        visited.add(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                dfs(neighbor)
        order.append(node)

    for node in graph:
        if node not in visited:
            dfs(node)

    order.reverse()
    return order


# Directed Acyclic Graph (DAG)
dag = {
    "A": ["C"],
    "B": ["C", "D"],
    "C": ["E"],
    "D": ["F"],
    "E": ["F"],
    "F": [],
}

print("Topological order:", topological_sort(dag))
