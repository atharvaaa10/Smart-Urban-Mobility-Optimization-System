from flask import Blueprint, request, jsonify
import time
from .traversal import bfs, dfs
from .shortest_path import dijkstra, floyd_warshall
from .mst import prim, kruskal

graph_bp = Blueprint('graph', __name__)


# ─── BFS ──────────────────────────────────────────────────────────────────────

@graph_bp.route('/bfs', methods=['POST'])
def run_bfs():
    data = request.get_json()
    if not data or 'graph' not in data or 'start' not in data:
        return jsonify({"error": "Missing 'graph' or 'start' in payload"}), 400

    # graph: {"A": ["B", "C"], "B": ["D"], ...}
    graph = data['graph']
    start = data['start']

    if start not in graph:
        return jsonify({"error": f"Start node '{start}' not found in graph"}), 400

    t0 = time.time()
    traversal, edges = bfs(graph, start)
    elapsed = time.time() - t0

    return jsonify({
        "traversal": traversal,
        "edges_traversed": edges,
        "time": f"{elapsed:.6f} seconds"
    })


# ─── DFS ──────────────────────────────────────────────────────────────────────

@graph_bp.route('/dfs', methods=['POST'])
def run_dfs():
    data = request.get_json()
    if not data or 'graph' not in data or 'start' not in data:
        return jsonify({"error": "Missing 'graph' or 'start' in payload"}), 400

    graph = data['graph']
    start = data['start']

    if start not in graph:
        return jsonify({"error": f"Start node '{start}' not found in graph"}), 400

    t0 = time.time()
    traversal, edges = dfs(graph, start)
    elapsed = time.time() - t0

    return jsonify({
        "traversal": traversal,
        "edges_traversed": edges,
        "time": f"{elapsed:.6f} seconds"
    })


# ─── Dijkstra ─────────────────────────────────────────────────────────────────

@graph_bp.route('/dijkstra', methods=['POST'])
def run_dijkstra():
    data = request.get_json()
    if not data or 'graph' not in data or 'start' not in data:
        return jsonify({"error": "Missing 'graph' or 'start' in payload"}), 400

    # graph: {"A": [["B", 4], ["C", 1]], ...}  (adjacency list with weights)
    graph = {k: [tuple(e) for e in v] for k, v in data['graph'].items()}
    start = data['start']
    end = data.get('end', None)

    if start not in graph:
        return jsonify({"error": f"Start node '{start}' not found in graph"}), 400

    t0 = time.time()
    dist_map, path, steps = dijkstra(graph, start, end)
    elapsed = time.time() - t0

    return jsonify({
        "distances": dist_map,
        "path": path,
        "steps": steps,
        "time": f"{elapsed:.6f} seconds"
    })


# ─── Floyd-Warshall ───────────────────────────────────────────────────────────

@graph_bp.route('/floyd-warshall', methods=['POST'])
def run_floyd_warshall():
    data = request.get_json()
    if not data or 'nodes' not in data or 'edges' not in data:
        return jsonify({"error": "Missing 'nodes' or 'edges' in payload"}), 400

    # nodes: ["A", "B", "C"]
    # edges: [{"from": "A", "to": "B", "weight": 3}, ...]
    nodes = data['nodes']
    edges = data['edges']

    t0 = time.time()
    dist_map, next_map, steps = floyd_warshall(nodes, edges)
    elapsed = time.time() - t0

    return jsonify({
        "distance_matrix": dist_map,
        "next_matrix": next_map,
        "steps": steps,
        "time": f"{elapsed:.6f} seconds"
    })


# ─── Prim's MST ───────────────────────────────────────────────────────────────

@graph_bp.route('/prim', methods=['POST'])
def run_prim():
    data = request.get_json()
    if not data or 'graph' not in data or 'start' not in data:
        return jsonify({"error": "Missing 'graph' or 'start' in payload"}), 400

    # graph: {"A": [["B", 2], ["C", 3]], ...}
    graph = {k: [tuple(e) for e in v] for k, v in data['graph'].items()}
    start = data['start']

    if start not in graph:
        return jsonify({"error": f"Start node '{start}' not found in graph"}), 400

    t0 = time.time()
    mst_edges, total_cost, steps = prim(graph, start)
    elapsed = time.time() - t0

    return jsonify({
        "mst_edges": mst_edges,
        "total_cost": total_cost,
        "steps": steps,
        "time": f"{elapsed:.6f} seconds"
    })


# ─── Kruskal's MST ────────────────────────────────────────────────────────────

@graph_bp.route('/kruskal', methods=['POST'])
def run_kruskal():
    data = request.get_json()
    if not data or 'nodes' not in data or 'edges' not in data:
        return jsonify({"error": "Missing 'nodes' or 'edges' in payload"}), 400

    # nodes: ["A", "B", "C"]
    # edges: [{"from": "A", "to": "B", "weight": 2}, ...]
    nodes = data['nodes']
    edges = data['edges']

    t0 = time.time()
    mst_edges, total_cost, steps = kruskal(nodes, edges)
    elapsed = time.time() - t0

    return jsonify({
        "mst_edges": mst_edges,
        "total_cost": total_cost,
        "steps": steps,
        "time": f"{elapsed:.6f} seconds"
    })
