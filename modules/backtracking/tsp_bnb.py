"""
Travelling Salesman Problem — Branch and Bound
Uses a lower-bound cost matrix reduction approach.
Works on a complete (or partial) distance matrix.
"""

import math


def solve_tsp_bnb(dist_matrix):
    """
    Solve TSP using Branch and Bound with cost matrix reduction.

    Args:
        dist_matrix: 2D list (n×n) of distances.
                     Use float('inf') or None for no direct edge.
                     Diagonal must be 0 or inf (no self-loop cost).

    Returns:
        best_path  : list of node indices in visit order (starting and ending at 0)
        best_cost  : int/float, total cost of the best tour found
        steps      : list of step dicts explored during search
        nodes_explored: number of B&B nodes evaluated
    """
    n = len(dist_matrix)

    # Sanitize: replace None / 0 on diagonal with inf
    matrix = []
    for i in range(n):
        row = []
        for j in range(n):
            val = dist_matrix[i][j]
            if val is None or (i == j):
                row.append(math.inf)
            else:
                row.append(float(val))
        matrix.append(row)

    steps = []
    nodes_explored = [0]

    best_cost = [math.inf]
    best_path = [[]]

    def reduce_matrix(mat):
        """
        Reduce a cost matrix: subtract row/col minimums.
        Returns (reduced_matrix, reduction_cost).
        """
        import copy
        m = copy.deepcopy(mat)
        cost = 0

        # Row reduction
        for i in range(n):
            row_min = min(m[i])
            if row_min == math.inf:
                continue
            if row_min > 0:
                cost += row_min
                m[i] = [v - row_min for v in m[i]]

        # Column reduction
        for j in range(n):
            col_min = min(m[i][j] for i in range(n))
            if col_min == math.inf:
                continue
            if col_min > 0:
                cost += col_min
                for i in range(n):
                    m[i][j] -= col_min

        return m, cost

    def branch(mat, path, cost):
        """Recursive Branch and Bound."""
        nodes_explored[0] += 1
        current = path[-1]

        if len(path) == n:
            # Last edge back to start
            return_cost = mat[current][path[0]]
            if return_cost == math.inf:
                steps.append({
                    "event": "pruned",
                    "path": path[:],
                    "reason": "no return edge to start"
                })
                return
            total = cost + return_cost
            full_path = path + [path[0]]
            steps.append({
                "event": "leaf",
                "path": full_path,
                "total_cost": total
            })
            if total < best_cost[0]:
                best_cost[0] = total
                best_path[0] = full_path
                steps.append({
                    "event": "new_best",
                    "path": full_path,
                    "cost": total
                })
            return

        # Try each unvisited city
        for city in range(n):
            if city in path:
                continue
            if mat[current][city] == math.inf:
                continue

            # Build child matrix: set row `current` and col `city` to inf,
            # also set mat[city][path[0]] = inf to prevent premature return
            import copy
            child_mat = copy.deepcopy(mat)
            for k in range(n):
                child_mat[current][k] = math.inf
                child_mat[k][city] = math.inf
            child_mat[city][path[0]] = math.inf

            reduced, reduction_cost = reduce_matrix(child_mat)
            child_cost = cost + mat[current][city] + reduction_cost

            steps.append({
                "event": "branch",
                "from": current,
                "to": city,
                "path_so_far": path + [city],
                "lower_bound": child_cost
            })

            # Prune if lower bound already exceeds best known cost
            if child_cost >= best_cost[0]:
                steps.append({
                    "event": "pruned",
                    "from": current,
                    "to": city,
                    "lower_bound": child_cost,
                    "best_known": best_cost[0],
                    "reason": "lower bound ≥ best cost"
                })
                continue

            branch(reduced, path + [city], child_cost)

    # Initial matrix reduction
    init_mat, init_cost = reduce_matrix(matrix)
    steps.append({
        "event": "init",
        "initial_lower_bound": init_cost,
        "start_node": 0
    })

    branch(init_mat, [0], init_cost)

    # Serialize inf to None for JSON
    final_cost = best_cost[0] if best_cost[0] != math.inf else None

    return best_path[0], final_cost, steps, nodes_explored[0]
