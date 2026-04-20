import heapq


# ─── Union-Find helper for Kruskal ────────────────────────────────────────────

class UnionFind:
    def __init__(self, nodes):
        self.parent = {n: n for n in nodes}
        self.rank = {n: 0 for n in nodes}

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False  # already in same set (cycle)
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        return True


# ─── Prim's Algorithm ─────────────────────────────────────────────────────────

def prim(graph, start):
    """
    Computes the Minimum Spanning Tree (MST) of a graph using Prim's algorithm.

    Args:
        graph (dict): Weighted adjacency list {node: [(neighbor, weight)]}.
        start (str): The node to begin the MST from.

    Returns:
        tuple: (mst_edges, total_cost, steps)
    """
    visited = set([start])
    heap = [(w, start, v) for v, w in graph.get(start, [])]
    heapq.heapify(heap)

    mst_edges = []
    total_cost = 0
    steps = []

    steps.append({"action": f"Start at node '{start}'", "visited": list(visited)})

    while heap:
        w, u, v = heapq.heappop(heap)
        if v in visited:
            steps.append({
                "action": f"Skipped edge {u} → {v} (weight {w}): node '{v}' already in MST",
                "skipped": True
            })
            continue

        visited.add(v)
        mst_edges.append({"from": u, "to": v, "weight": w})
        total_cost += w

        steps.append({
            "action": f"Added edge {u} → {v} with weight {w} to MST",
            "edge": {"from": u, "to": v, "weight": w},
            "total_cost_so_far": total_cost
        })

        for neighbor, weight in graph.get(v, []):
            if neighbor not in visited:
                heapq.heappush(heap, (weight, v, neighbor))

    return mst_edges, total_cost, steps


# ─── Kruskal's Algorithm ──────────────────────────────────────────────────────

def kruskal(nodes, edges):
    """
    Kruskal's MST using Union-Find.
    nodes: list of node names
    edges: list of dicts [{"from": u, "to": v, "weight": w}, ...]
    Returns: mst_edges, total_cost, steps
    """
    sorted_edges = sorted(edges, key=lambda e: e['weight'])
    uf = UnionFind(nodes)

    mst_edges = []
    total_cost = 0
    steps = []

    steps.append({
        "action": "Sorted all edges by weight (ascending)",
        "sorted_edges": sorted_edges
    })

    for edge in sorted_edges:
        u, v, w = edge['from'], edge['to'], edge['weight']
        if uf.union(u, v):
            mst_edges.append(edge)
            total_cost += w
            steps.append({
                "action": f"Added edge {u} — {v} (weight {w}) to MST",
                "edge": edge,
                "total_cost_so_far": total_cost
            })
        else:
            steps.append({
                "action": f"Skipped edge {u} — {v} (weight {w}): would form a cycle",
                "skipped": True,
                "edge": edge
            })

    return mst_edges, total_cost, steps
