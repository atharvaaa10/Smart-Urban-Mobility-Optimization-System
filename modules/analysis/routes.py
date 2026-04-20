from flask import Blueprint, request, jsonify
import time
from .complexity import get_all, get_by_module, get_entry
from .comparisons import compare_sorting, compare_knapsack, compare_tsp

analysis_bp = Blueprint('analysis', __name__)


# ─── Default size sets ────────────────────────────────────────────────────────

_DEFAULT_SORT_SIZES     = [50, 100, 250, 500, 1000, 2500, 5000]
_DEFAULT_KNAPSACK_SIZES = [5, 10, 20, 50, 100, 200]
_DEFAULT_TSP_SIZES      = [3, 4, 5, 6, 7, 8, 9, 10]


# ─── GET /api/analysis/complexity ─────────────────────────────────────────────

@analysis_bp.route('/complexity', methods=['GET'])
def get_complexity():
    """
    GET /api/analysis/complexity
    Optional query param: ?module=Graph

    Returns the full complexity registry, or entries for a specific module.
    """
    module_filter = request.args.get('module', '').strip()

    if module_filter:
        data = get_by_module(module_filter)
        if not data:
            return jsonify({"error": f"No entries found for module '{module_filter}'"}), 404
    else:
        data = get_all()

    return jsonify({
        "count": len(data),
        "algorithms": data
    })


@analysis_bp.route('/complexity/<algorithm_key>', methods=['GET'])
def get_single_complexity(algorithm_key):
    """
    GET /api/analysis/complexity/<algorithm_key>
    e.g. /api/analysis/complexity/merge_sort

    Returns complexity info for a specific algorithm.
    """
    entry = get_entry(algorithm_key)
    if entry is None:
        return jsonify({"error": f"Algorithm '{algorithm_key}' not found in registry"}), 404
    return jsonify(entry)


# ─── POST /api/analysis/sorting ───────────────────────────────────────────────

@analysis_bp.route('/sorting', methods=['POST'])
def run_sorting_comparison():
    """
    POST /api/analysis/sorting
    Body (all fields optional):
    {
        "sizes" : [50, 100, 500, 1000],   // default: [50,100,250,500,1000,2500,5000]
        "order" : "random",               // "random" | "sorted" | "reverse"
        "seed"  : 42
    }

    Returns:
    {
        "input_sizes"  : [...],
        "times"        : { "merge_sort": [...], "quick_sort": [...] },
        "comparisons"  : { "merge_sort": [...], "quick_sort": [...] },
        "complexity"   : { "merge_sort": {...}, "quick_sort": {...} },
        "time"         : "total wall-clock seconds"
    }
    """
    data = request.get_json() or {}

    sizes = data.get('sizes', _DEFAULT_SORT_SIZES)
    order = data.get('order', 'random')
    seed  = data.get('seed', 42)

    if not isinstance(sizes, list) or not all(isinstance(s, int) and s > 0 for s in sizes):
        return jsonify({"error": "'sizes' must be a list of positive integers"}), 400
    if order not in ('random', 'sorted', 'reverse'):
        return jsonify({"error": "'order' must be 'random', 'sorted', or 'reverse'"}), 400
    if max(sizes) > 50_000:
        return jsonify({"error": "Max allowed size is 50,000 per run"}), 400

    t0 = time.time()
    result = compare_sorting(sizes, order=order, seed=seed)
    result['wall_clock'] = f"{time.time() - t0:.4f} seconds"

    return jsonify(result)


# ─── POST /api/analysis/knapsack ──────────────────────────────────────────────

@analysis_bp.route('/knapsack', methods=['POST'])
def run_knapsack_comparison():
    """
    POST /api/analysis/knapsack
    Body (all fields optional):
    {
        "sizes"    : [5, 10, 20, 50, 100],  // number of items per run
        "capacity" : 100,
        "seed"     : 42
    }

    Returns:
    {
        "input_sizes" : [...],
        "capacity"    : ...,
        "times"       : { "greedy_fractional": [...], "dp_01": [...] },
        "values"      : { "greedy_fractional": [...], "dp_01": [...] },
        "complexity"  : { ... },
        "wall_clock"  : "..."
    }
    """
    data = request.get_json() or {}

    sizes    = data.get('sizes', _DEFAULT_KNAPSACK_SIZES)
    capacity = data.get('capacity', 100)
    seed     = data.get('seed', 42)

    if not isinstance(sizes, list) or not all(isinstance(s, int) and s > 0 for s in sizes):
        return jsonify({"error": "'sizes' must be a list of positive integers"}), 400
    if not isinstance(capacity, int) or capacity < 1:
        return jsonify({"error": "'capacity' must be a positive integer"}), 400
    if max(sizes) > 500:
        return jsonify({"error": "Max item count is 500 per run (DP is O(n·W))"}), 400

    t0 = time.time()
    result = compare_knapsack(sizes, capacity=capacity, seed=seed)
    result['wall_clock'] = f"{time.time() - t0:.4f} seconds"

    return jsonify(result)


# ─── POST /api/analysis/tsp ───────────────────────────────────────────────────

@analysis_bp.route('/tsp', methods=['POST'])
def run_tsp_comparison():
    """
    POST /api/analysis/tsp
    Body (all fields optional):
    {
        "sizes" : [3, 4, 5, 6, 7, 8],   // city counts (max 12 each)
        "seed"  : 42
    }

    Returns:
    {
        "input_sizes" : [...],
        "times"       : { "tsp_dp": [...], "tsp_bnb": [...] },
        "costs"       : { "tsp_dp": [...], "tsp_bnb": [...] },
        "complexity"  : { ... },
        "wall_clock"  : "..."
    }

    Note: sizes > 12 are silently skipped (exponential algorithms).
    """
    data = request.get_json() or {}

    sizes = data.get('sizes', _DEFAULT_TSP_SIZES)
    seed  = data.get('seed', 42)

    if not isinstance(sizes, list) or not all(isinstance(s, int) and s > 0 for s in sizes):
        return jsonify({"error": "'sizes' must be a list of positive integers"}), 400

    # Warn if any sizes are over the hard cap
    over_limit = [s for s in sizes if s > 12]
    sizes = [s for s in sizes if s <= 12]

    if not sizes:
        return jsonify({"error": "All sizes exceeded the 12-city limit for TSP B&B"}), 400

    t0 = time.time()
    result = compare_tsp(sizes, seed=seed)
    result['wall_clock'] = f"{time.time() - t0:.4f} seconds"

    if over_limit:
        result['warning'] = f"Sizes {over_limit} were skipped (max 12 cities for exponential TSP algorithms)"

    return jsonify(result)


# ─── GET /api/analysis/summary ────────────────────────────────────────────────

@analysis_bp.route('/summary', methods=['GET'])
def get_summary():
    """
    GET /api/analysis/summary

    Returns a high-level overview of all available comparisons and their
    default parameters, useful for frontend dashboard initialization.
    """
    return jsonify({
        "comparisons": [
            {
                "id":          "sorting",
                "title":       "Sorting: Merge Sort vs Quick Sort",
                "endpoint":    "POST /api/analysis/sorting",
                "algorithms":  ["merge_sort", "quick_sort"],
                "default_sizes": _DEFAULT_SORT_SIZES,
                "x_axis":      "Input Size (n)",
                "y_axis":      "Execution Time (seconds)"
            },
            {
                "id":          "knapsack",
                "title":       "Knapsack: Greedy Fractional vs DP 0/1",
                "endpoint":    "POST /api/analysis/knapsack",
                "algorithms":  ["greedy_fractional", "dp_01"],
                "default_sizes": _DEFAULT_KNAPSACK_SIZES,
                "x_axis":      "Number of Items (n)",
                "y_axis":      "Execution Time (seconds)"
            },
            {
                "id":          "tsp",
                "title":       "TSP: Held-Karp DP vs Branch & Bound",
                "endpoint":    "POST /api/analysis/tsp",
                "algorithms":  ["tsp_dp", "tsp_bnb"],
                "default_sizes": _DEFAULT_TSP_SIZES,
                "x_axis":      "Number of Cities (n)",
                "y_axis":      "Execution Time (seconds)"
            }
        ],
        "total_algorithms_tracked": len(get_all())
    })
