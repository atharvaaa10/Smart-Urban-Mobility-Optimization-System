from flask import Blueprint, request, jsonify
import time
from .knapsack import solve_01_knapsack
from .lcs import solve_lcs
from .tsp import solve_tsp

dp_bp = Blueprint('dynamic_programming', __name__)


@dp_bp.route('/knapsack', methods=['POST'])
def run_knapsack():
    data = request.get_json()
    if not data or 'items' not in data or 'capacity' not in data:
        return jsonify({"error": "Missing 'items' or 'capacity' in payload"}), 400

    items = data['items']
    capacity = data['capacity']
    # items: [{"id": "A", "weight": 2, "value": 6}, ...]

    start = time.time()
    selected_items, max_value, dp_table = solve_01_knapsack(items, capacity)
    elapsed = time.time() - start

    return jsonify({
        "selected_items": selected_items,
        "max_value": max_value,
        "dp_table": dp_table,
        "time": f"{elapsed:.6f} seconds"
    })


@dp_bp.route('/lcs', methods=['POST'])
def run_lcs():
    data = request.get_json()
    if not data or 's1' not in data or 's2' not in data:
        return jsonify({"error": "Missing 's1' or 's2' in payload"}), 400

    s1 = data['s1']
    s2 = data['s2']

    start = time.time()
    lcs_string, lcs_length, dp_table = solve_lcs(s1, s2)
    elapsed = time.time() - start

    return jsonify({
        "lcs_string": lcs_string,
        "lcs_length": lcs_length,
        "dp_table": dp_table,
        "time": f"{elapsed:.6f} seconds"
    })


@dp_bp.route('/tsp', methods=['POST'])
def run_tsp():
    data = request.get_json()
    if not data or 'distance_matrix' not in data:
        return jsonify({"error": "Missing 'distance_matrix' in payload"}), 400

    dist_matrix = data['distance_matrix']
    # dist_matrix: 2D list of ints/floats, e.g.
    # [[0, 10, 15, 20], [10, 0, 35, 25], ...]
    # Use null or a very large number for no direct edge

    # Replace None with float('inf')
    n = len(dist_matrix)
    for i in range(n):
        for j in range(n):
            if dist_matrix[i][j] is None:
                dist_matrix[i][j] = float('inf')

    if n > 15:
        return jsonify({"error": "TSP bitmask DP is limited to 15 cities for performance reasons"}), 400

    start = time.time()
    path, min_cost, dp_memo = solve_tsp(dist_matrix)
    elapsed = time.time() - start

    return jsonify({
        "optimal_path": path,
        "min_cost": min_cost,
        "dp_memo": dp_memo,
        "time": f"{elapsed:.6f} seconds"
    })
