from flask import Blueprint, request, jsonify
import time
from .n_queens import solve_n_queens
from .graph_coloring import solve_graph_coloring, chromatic_number
from .tsp_bnb import solve_tsp_bnb

backtracking_bp = Blueprint('backtracking', __name__)


# ─── N-Queens ─────────────────────────────────────────────────────────────────

@backtracking_bp.route('/n-queens', methods=['POST'])
def run_n_queens():
    """
    POST /api/backtracking/n-queens
    Body: { "n": 8 }

    Returns all solutions, their board grids, and the exploration step log.
    Limited to n ≤ 12 for performance.
    """
    data = request.get_json()
    if not data or 'n' not in data:
        return jsonify({"error": "Missing 'n' in payload"}), 400

    n = data['n']
    if not isinstance(n, int) or n < 1:
        return jsonify({"error": "'n' must be a positive integer"}), 400
    if n > 12:
        return jsonify({"error": "N-Queens is limited to n ≤ 12 for performance reasons"}), 400

    t0 = time.time()
    solutions, boards, steps, total_steps = solve_n_queens(n)
    elapsed = time.time() - t0

    return jsonify({
        "n": n,
        "solution_count": len(solutions),
        "solutions": solutions,        # list of column-index arrays
        "boards": boards,              # list of n×n board strings
        "steps": steps,               # full backtracking trace
        "nodes_explored": total_steps,
        "time": f"{elapsed:.6f} seconds"
    })


# ─── Graph Coloring ───────────────────────────────────────────────────────────

@backtracking_bp.route('/graph-coloring', methods=['POST'])
def run_graph_coloring():
    """
    POST /api/backtracking/graph-coloring
    Body:
    {
        "graph": {"A": ["B", "C"], "B": ["A", "C"], "C": ["A", "B"]},
        "num_colors": 3          // optional; omit to find chromatic number
    }

    graph: adjacency list (undirected, both directions should be listed).
    num_colors: if provided, tries to color with exactly that many colors.
                if omitted, finds the chromatic number automatically.
    """
    data = request.get_json()
    if not data or 'graph' not in data:
        return jsonify({"error": "Missing 'graph' in payload"}), 400

    graph = data['graph']
    if not graph:
        return jsonify({"error": "'graph' must be a non-empty adjacency list"}), 400

    find_chromatic = 'num_colors' not in data
    num_colors = data.get('num_colors', None)

    if not find_chromatic:
        if not isinstance(num_colors, int) or num_colors < 1:
            return jsonify({"error": "'num_colors' must be a positive integer"}), 400

    t0 = time.time()

    if find_chromatic:
        min_colors, coloring, steps = chromatic_number(graph)
        solvable = coloring is not None
        elapsed = time.time() - t0
        return jsonify({
            "chromatic_number": min_colors,
            "coloring": coloring,
            "is_solvable": solvable,
            "steps": steps,
            "nodes_explored": len(steps),
            "time": f"{elapsed:.6f} seconds"
        })
    else:
        coloring, solvable, steps, explored = solve_graph_coloring(graph, num_colors)
        elapsed = time.time() - t0
        return jsonify({
            "num_colors_requested": num_colors,
            "coloring": coloring,
            "is_solvable": solvable,
            "steps": steps,
            "nodes_explored": explored,
            "time": f"{elapsed:.6f} seconds"
        })


# ─── TSP — Branch and Bound ───────────────────────────────────────────────────

@backtracking_bp.route('/tsp-bnb', methods=['POST'])
def run_tsp_bnb():
    """
    POST /api/backtracking/tsp-bnb
    Body:
    {
        "distance_matrix": [
            [0,   10,  15,  20],
            [10,   0,  35,  25],
            [15,  35,   0,  30],
            [20,  25,  30,   0]
        ]
    }

    Use null for no direct edge between two cities.
    Limited to ≤ 12 cities for performance.
    """
    data = request.get_json()
    if not data or 'distance_matrix' not in data:
        return jsonify({"error": "Missing 'distance_matrix' in payload"}), 400

    dist_matrix = data['distance_matrix']

    if not isinstance(dist_matrix, list) or len(dist_matrix) == 0:
        return jsonify({"error": "'distance_matrix' must be a non-empty 2D list"}), 400

    n = len(dist_matrix)
    for row in dist_matrix:
        if len(row) != n:
            return jsonify({"error": "distance_matrix must be a square (n×n) matrix"}), 400

    if n > 12:
        return jsonify({"error": "TSP B&B is limited to ≤ 12 cities for performance reasons"}), 400
    if n < 2:
        return jsonify({"error": "Need at least 2 cities"}), 400

    # Replace None with float('inf')
    for i in range(n):
        for j in range(n):
            if dist_matrix[i][j] is None:
                dist_matrix[i][j] = float('inf')

    t0 = time.time()
    best_path, best_cost, steps, nodes_explored = solve_tsp_bnb(dist_matrix)
    elapsed = time.time() - t0

    return jsonify({
        "optimal_path": best_path,
        "min_cost": best_cost,
        "steps": steps,
        "nodes_explored": nodes_explored,
        "time": f"{elapsed:.6f} seconds"
    })
