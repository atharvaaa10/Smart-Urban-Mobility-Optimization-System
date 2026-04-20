"""
comparisons.py
==============
Runs head-to-head algorithm benchmarks and returns graph-ready data:
{
    "input_sizes" : [...],
    "times"       : { algorithm_a: [...], algorithm_b: [...] },
    "complexity"  : { algorithm_a: {...}, algorithm_b: {...} }
}

Three comparison families:
  1. Sorting      — Merge Sort vs Quick Sort
  2. Knapsack     — Greedy Fractional vs DP 0/1
  3. TSP          — Held-Karp DP vs Branch & Bound
"""

import time
import random
import math

from modules.divide_conquer.sorting import merge_sort_wrapper, quick_sort_wrapper
from modules.greedy.knapsack import solve_fractional_knapsack
from modules.dynamic_programming.knapsack import solve_01_knapsack
from modules.dynamic_programming.tsp import solve_tsp
from modules.backtracking.tsp_bnb import solve_tsp_bnb
from modules.analysis.complexity import COMPLEXITY_REGISTRY


# ── Helpers ───────────────────────────────────────────────────────────────────

def _measure(func, *args):
    """Run func(*args) and return (result, elapsed_seconds)."""
    t0 = time.perf_counter()
    result = func(*args)
    return result, time.perf_counter() - t0


def _random_array(size, order="random", lo=1, hi=10000):
    """Generate an integer array of given size and ordering."""
    arr = [random.randint(lo, hi) for _ in range(size)]
    if order == "sorted":
        arr.sort()
    elif order == "reverse":
        arr.sort(reverse=True)
    return arr


def _random_items(n, max_weight=20, max_value=100):
    """Generate n random knapsack items."""
    return [
        {"id": str(i), "weight": random.randint(1, max_weight), "value": random.randint(1, max_value)}
        for i in range(n)
    ]


def _random_dist_matrix(n, lo=10, hi=100):
    """Generate a symmetric n×n distance matrix with 0 on diagonal."""
    mat = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            d = random.randint(lo, hi)
            mat[i][j] = d
            mat[j][i] = d
    return mat


# ── 1. Sorting Comparison ─────────────────────────────────────────────────────

def compare_sorting(sizes, order="random", seed=42):
    """
    Benchmark Merge Sort vs Quick Sort across multiple input sizes.

    Args:
        sizes  : list[int] — e.g. [100, 500, 1000, 5000]
        order  : "random" | "sorted" | "reverse"
        seed   : int, RNG seed for reproducibility

    Returns:
        {
            "input_sizes": [...],
            "times": {
                "merge_sort": [...],   # seconds per size
                "quick_sort": [...]
            },
            "comparisons": {
                "merge_sort": [...],   # comparison counts per size
                "quick_sort": [...]
            },
            "complexity": {
                "merge_sort": { time_best, time_avg, time_worst, space, ... },
                "quick_sort": { ... }
            }
        }
    """
    random.seed(seed)

    merge_times, quick_times = [], []
    merge_cmps,  quick_cmps  = [], []

    for size in sizes:
        arr = _random_array(size, order)

        _, t = _measure(merge_sort_wrapper, arr[:])
        merge_times.append(round(t, 8))

        _, t = _measure(quick_sort_wrapper, arr[:])
        quick_times.append(round(t, 8))

        # Comparison counts (cheap — rerun on same data)
        _, _, mc = merge_sort_wrapper(arr[:])
        merge_cmps.append(mc)

        _, _, qc = quick_sort_wrapper(arr[:])
        quick_cmps.append(qc)

    return {
        "input_sizes": sizes,
        "order": order,
        "times": {
            "merge_sort": merge_times,
            "quick_sort": quick_times,
        },
        "comparisons": {
            "merge_sort": merge_cmps,
            "quick_sort": quick_cmps,
        },
        "complexity": {
            "merge_sort": COMPLEXITY_REGISTRY["merge_sort"],
            "quick_sort": COMPLEXITY_REGISTRY["quick_sort"],
        }
    }


# ── 2. Knapsack Comparison ────────────────────────────────────────────────────

def compare_knapsack(sizes, capacity=100, seed=42):
    """
    Benchmark Greedy Fractional Knapsack vs DP 0/1 Knapsack.

    Args:
        sizes    : list[int] — number of items, e.g. [5, 10, 20, 50, 100]
        capacity : int, knapsack weight limit
        seed     : int

    Returns:
        {
            "input_sizes": [...],
            "capacity": ...,
            "times": {
                "greedy_fractional": [...],
                "dp_01": [...]
            },
            "values": {
                "greedy_fractional": [...],   # total values achieved
                "dp_01": [...]
            },
            "complexity": { ... }
        }
    """
    random.seed(seed)

    g_times, dp_times = [], []
    g_vals,  dp_vals  = [], []

    for size in sizes:
        items = _random_items(size)

        (_, g_val, _), t = _measure(solve_fractional_knapsack, items, capacity)
        g_times.append(round(t, 8))
        g_vals.append(round(g_val, 4))

        (_, dp_val, _), t = _measure(solve_01_knapsack, items, capacity)
        dp_times.append(round(t, 8))
        dp_vals.append(dp_val)

    return {
        "input_sizes": sizes,
        "capacity": capacity,
        "times": {
            "greedy_fractional": g_times,
            "dp_01":             dp_times,
        },
        "values": {
            "greedy_fractional": g_vals,
            "dp_01":             dp_vals,
        },
        "complexity": {
            "greedy_fractional": COMPLEXITY_REGISTRY["fractional_knapsack"],
            "dp_01":             COMPLEXITY_REGISTRY["knapsack_01_dp"],
        }
    }


# ── 3. TSP Comparison ─────────────────────────────────────────────────────────

def compare_tsp(sizes, seed=42):
    """
    Benchmark TSP Held-Karp DP vs Branch & Bound across city counts.

    Args:
        sizes : list[int] — city counts, e.g. [3, 4, 5, 6, 7, 8]
                Both algorithms cap at 12 cities — values > 12 are skipped.
        seed  : int

    Returns:
        {
            "input_sizes": [...],    # only sizes that were actually run
            "times": {
                "tsp_dp":  [...],
                "tsp_bnb": [...]
            },
            "costs": {
                "tsp_dp":  [...],    # optimal tour cost per size
                "tsp_bnb": [...]
            },
            "complexity": { ... }
        }
    """
    random.seed(seed)

    valid_sizes = [s for s in sizes if 2 <= s <= 12]

    dp_times,  bnb_times  = [], []
    dp_costs,  bnb_costs  = [], []

    for size in valid_sizes:
        mat = _random_dist_matrix(size)

        # Replace diagonal with inf for DP solver
        dp_mat = [row[:] for row in mat]
        for i in range(size):
            dp_mat[i][i] = float('inf')

        (path_dp, cost_dp, _), t = _measure(solve_tsp, dp_mat)
        dp_times.append(round(t, 8))
        dp_costs.append(cost_dp if cost_dp != -1 else None)

        (path_bnb, cost_bnb, _, _), t = _measure(solve_tsp_bnb, mat)
        bnb_times.append(round(t, 8))
        bnb_costs.append(cost_bnb)

    return {
        "input_sizes": valid_sizes,
        "times": {
            "tsp_dp":  dp_times,
            "tsp_bnb": bnb_times,
        },
        "costs": {
            "tsp_dp":  dp_costs,
            "tsp_bnb": bnb_costs,
        },
        "complexity": {
            "tsp_dp":  COMPLEXITY_REGISTRY["tsp_dp"],
            "tsp_bnb": COMPLEXITY_REGISTRY["tsp_bnb"],
        }
    }
