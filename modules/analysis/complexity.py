"""
complexity.py
=============
Static registry of theoretical time/space complexity for every algorithm
implemented in this project. Used by the frontend to annotate charts.

Each entry follows the schema:
{
    "name"       : human-readable label,
    "module"     : phase / module it belongs to,
    "time_best"  : Big-O string (best case),
    "time_avg"   : Big-O string (average case),
    "time_worst" : Big-O string (worst case),
    "space"      : Big-O string (auxiliary space),
    "stable"     : bool (sorting algorithms only, else None),
    "notes"      : short description
}
"""

COMPLEXITY_REGISTRY = {

    # ── Divide & Conquer ──────────────────────────────────────────────────────
    "merge_sort": {
        "name": "Merge Sort",
        "module": "Divide & Conquer",
        "time_best":  "O(n log n)",
        "time_avg":   "O(n log n)",
        "time_worst": "O(n log n)",
        "space": "O(n)",
        "stable": True,
        "notes": "Consistent performance; extra space for merged arrays."
    },
    "quick_sort": {
        "name": "Quick Sort",
        "module": "Divide & Conquer",
        "time_best":  "O(n log n)",
        "time_avg":   "O(n log n)",
        "time_worst": "O(n²)",
        "space": "O(log n)",
        "stable": False,
        "notes": "Fast in practice; worst case on sorted/nearly-sorted input."
    },
    "binary_search": {
        "name": "Binary Search",
        "module": "Divide & Conquer",
        "time_best":  "O(1)",
        "time_avg":   "O(log n)",
        "time_worst": "O(log n)",
        "space": "O(1)",
        "stable": None,
        "notes": "Requires sorted array."
    },

    # ── Greedy ────────────────────────────────────────────────────────────────
    "fractional_knapsack": {
        "name": "Fractional Knapsack (Greedy)",
        "module": "Greedy",
        "time_best":  "O(n log n)",
        "time_avg":   "O(n log n)",
        "time_worst": "O(n log n)",
        "space": "O(n)",
        "stable": None,
        "notes": "Optimal for fractional items; not applicable to 0/1 knapsack."
    },
    "job_scheduling": {
        "name": "Job Scheduling (Greedy)",
        "module": "Greedy",
        "time_best":  "O(n log n)",
        "time_avg":   "O(n log n)",
        "time_worst": "O(n log n)",
        "space": "O(n)",
        "stable": None,
        "notes": "Maximize jobs within deadlines."
    },

    # ── Dynamic Programming ───────────────────────────────────────────────────
    "knapsack_01_dp": {
        "name": "0/1 Knapsack (DP)",
        "module": "Dynamic Programming",
        "time_best":  "O(n·W)",
        "time_avg":   "O(n·W)",
        "time_worst": "O(n·W)",
        "space": "O(n·W)",
        "stable": None,
        "notes": "W = knapsack capacity; pseudo-polynomial."
    },
    "lcs_dp": {
        "name": "Longest Common Subsequence (DP)",
        "module": "Dynamic Programming",
        "time_best":  "O(m·n)",
        "time_avg":   "O(m·n)",
        "time_worst": "O(m·n)",
        "space": "O(m·n)",
        "stable": None,
        "notes": "m, n = lengths of the two sequences."
    },
    "tsp_dp": {
        "name": "TSP — Held-Karp (DP + Bitmask)",
        "module": "Dynamic Programming",
        "time_best":  "O(2ⁿ · n²)",
        "time_avg":   "O(2ⁿ · n²)",
        "time_worst": "O(2ⁿ · n²)",
        "space": "O(2ⁿ · n)",
        "stable": None,
        "notes": "Exact dynamic programming; exponential but far better than brute force."
    },

    # ── Graph Algorithms ──────────────────────────────────────────────────────
    "bfs": {
        "name": "Breadth-First Search",
        "module": "Graph",
        "time_best":  "O(V + E)",
        "time_avg":   "O(V + E)",
        "time_worst": "O(V + E)",
        "space": "O(V)",
        "stable": None,
        "notes": "V = vertices, E = edges."
    },
    "dfs": {
        "name": "Depth-First Search",
        "module": "Graph",
        "time_best":  "O(V + E)",
        "time_avg":   "O(V + E)",
        "time_worst": "O(V + E)",
        "space": "O(V)",
        "stable": None,
        "notes": "V = vertices, E = edges."
    },
    "dijkstra": {
        "name": "Dijkstra's Shortest Path",
        "module": "Graph",
        "time_best":  "O((V + E) log V)",
        "time_avg":   "O((V + E) log V)",
        "time_worst": "O((V + E) log V)",
        "space": "O(V)",
        "stable": None,
        "notes": "Min-heap implementation; non-negative weights only."
    },
    "floyd_warshall": {
        "name": "Floyd-Warshall All-Pairs SP",
        "module": "Graph",
        "time_best":  "O(V³)",
        "time_avg":   "O(V³)",
        "time_worst": "O(V³)",
        "space": "O(V²)",
        "stable": None,
        "notes": "All-pairs shortest paths; handles negative weights."
    },
    "prim": {
        "name": "Prim's MST",
        "module": "Graph",
        "time_best":  "O((V + E) log V)",
        "time_avg":   "O((V + E) log V)",
        "time_worst": "O((V + E) log V)",
        "space": "O(V)",
        "stable": None,
        "notes": "Min-heap; grows MST from a seed node."
    },
    "kruskal": {
        "name": "Kruskal's MST",
        "module": "Graph",
        "time_best":  "O(E log E)",
        "time_avg":   "O(E log E)",
        "time_worst": "O(E log E)",
        "space": "O(V)",
        "stable": None,
        "notes": "Union-Find with path compression and union by rank."
    },

    # ── Backtracking / Branch & Bound ─────────────────────────────────────────
    "n_queens": {
        "name": "N-Queens (Backtracking)",
        "module": "Backtracking",
        "time_best":  "O(n!)",
        "time_avg":   "O(n!)",
        "time_worst": "O(n!)",
        "space": "O(n)",
        "stable": None,
        "notes": "Pruned via column and diagonal sets; actual branches explored << n!."
    },
    "graph_coloring": {
        "name": "Graph Coloring (Backtracking)",
        "module": "Backtracking",
        "time_best":  "O(k^V)",
        "time_avg":   "O(k^V)",
        "time_worst": "O(k^V)",
        "space": "O(V)",
        "stable": None,
        "notes": "k = colors, V = vertices; pruned heavily in practice."
    },
    "tsp_bnb": {
        "name": "TSP — Branch & Bound",
        "module": "Backtracking",
        "time_best":  "O(n²·2ⁿ)",
        "time_avg":   "O(n²·2ⁿ)",
        "time_worst": "O(n!)",
        "space": "O(n²)",
        "stable": None,
        "notes": "Lower-bound pruning via cost-matrix reduction; beats brute force significantly."
    },
}


def get_all():
    """Return the full complexity registry."""
    return COMPLEXITY_REGISTRY


def get_by_module(module_name: str):
    """Return entries filtered by module name (case-insensitive partial match)."""
    key = module_name.lower()
    return {
        alg: info for alg, info in COMPLEXITY_REGISTRY.items()
        if key in info["module"].lower()
    }


def get_entry(algorithm_key: str):
    """Return a single entry by its registry key, or None."""
    return COMPLEXITY_REGISTRY.get(algorithm_key)
