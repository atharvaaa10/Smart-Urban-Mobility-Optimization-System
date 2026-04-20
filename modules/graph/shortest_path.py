import heapq


def dijkstra(graph, start, end=None):
    """
    Finds the shortest path from a start node using Dijkstra's algorithm.

    Args:
        graph (dict): Weighted adjacency list {node: [(neighbor, weight)]}.
        start (str): The source node.
        end (str, optional): The target node for path reconstruction.

    Returns:
        tuple: (distances_dict, path_list, steps_log)
    """
    dist = {node: float('inf') for node in graph}
    dist[start] = 0
    prev = {node: None for node in graph}
    heap = [(0, start)]
    steps = []
    visited = set()

    while heap:
        cost, u = heapq.heappop(heap)
        if u in visited:
            continue
        visited.add(u)
        steps.append({
            "action": f"Visiting node '{u}' with current cost {cost}",
            "node": u,
            "cost": cost
        })

        for v, weight in graph.get(u, []):
            new_cost = cost + weight
            if new_cost < dist[v]:
                dist[v] = new_cost
                prev[v] = u
                heapq.heappush(heap, (new_cost, v))
                steps.append({
                    "action": f"Relaxed edge {u} → {v}: new cost = {new_cost}",
                    "from": u,
                    "to": v,
                    "cost": new_cost
                })

    # Reconstruct path to `end` if requested
    path = []
    if end is not None and end in dist:
        cur = end
        while cur is not None:
            path.append(cur)
            cur = prev[cur]
        path.reverse()
        if path[0] != start:
            path = []  # no valid path exists

    # Replace inf with None for JSON serialization
    serializable_dist = {k: (v if v != float('inf') else None) for k, v in dist.items()}

    return serializable_dist, path, steps


def floyd_warshall(nodes, edges):
    """
    Floyd-Warshall all-pairs shortest paths.
    nodes: list of node names/ids
    edges: list of dicts [{"from": u, "to": v, "weight": w}, ...]
    Returns: dist_matrix (dict of dicts), next_matrix (for path reconstruction), steps
    """
    INF = float('inf')
    n = len(nodes)
    idx = {node: i for i, node in enumerate(nodes)}

    # Initialize distance and next matrices
    dist = [[INF] * n for _ in range(n)]
    nxt = [[None] * n for _ in range(n)]

    for i in range(n):
        dist[i][i] = 0

    for edge in edges:
        u, v, w = edge['from'], edge['to'], edge['weight']
        i, j = idx[u], idx[v]
        if w < dist[i][j]:
            dist[i][j] = w
            nxt[i][j] = v

    steps = []
    # Core DP
    for k in range(n):
        kn = nodes[k]
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    nxt[i][j] = nxt[i][k]
                    steps.append({
                        "via": kn,
                        "from": nodes[i],
                        "to": nodes[j],
                        "new_cost": dist[i][j]
                    })

    # Serialize
    dist_map = {
        nodes[i]: {nodes[j]: (dist[i][j] if dist[i][j] != INF else None) for j in range(n)}
        for i in range(n)
    }
    next_map = {
        nodes[i]: {nodes[j]: nxt[i][j] for j in range(n)}
        for i in range(n)
    }

    return dist_map, next_map, steps
