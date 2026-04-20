"""
Graph Coloring — Backtracking
Assigns colors to graph nodes so no two adjacent nodes share a color.
Uses adjacency list representation.
"""


def solve_graph_coloring(graph, num_colors):
    """
    Solve the Graph Coloring problem using backtracking.

    Args:
        graph      : dict {node: [neighbor, ...]}  adjacency list (undirected)
        num_colors : int, maximum number of colors allowed

    Returns:
        coloring   : dict {node: color_number} or None if no solution exists
        is_solvable: bool
        steps      : list of step dicts (assign / conflict / backtrack / solved)
        nodes_explored: total assignments attempted
    """
    nodes = list(graph.keys())
    color_map = {}      # node -> assigned color (1-indexed)
    steps = []
    explored = [0]

    def is_safe(node, color):
        """Return True if `color` can be assigned to `node`."""
        for neighbor in graph.get(node, []):
            if color_map.get(neighbor) == color:
                return False
        return True

    def backtrack(idx):
        explored[0] += 1

        if idx == len(nodes):
            # All nodes colored
            steps.append({
                "event": "solution_found",
                "coloring": dict(color_map)
            })
            return True

        node = nodes[idx]
        for color in range(1, num_colors + 1):
            if is_safe(node, color):
                color_map[node] = color
                steps.append({
                    "event": "assign",
                    "node": node,
                    "color": color,
                    "current_coloring": dict(color_map)
                })

                if backtrack(idx + 1):
                    return True

                # Backtrack
                del color_map[node]
                steps.append({
                    "event": "backtrack",
                    "node": node,
                    "color_removed": color
                })
            else:
                conflict_neighbor = _find_conflict(graph, color_map, node, color)
                steps.append({
                    "event": "conflict",
                    "node": node,
                    "color": color,
                    "conflicting_neighbor": conflict_neighbor
                })

        return False

    solvable = backtrack(0)

    return (
        dict(color_map) if solvable else None,
        solvable,
        steps,
        explored[0]
    )


def _find_conflict(graph, color_map, node, color):
    """Return the neighbor that conflicts with the given color."""
    for neighbor in graph.get(node, []):
        if color_map.get(neighbor) == color:
            return neighbor
    return None


def chromatic_number(graph):
    """
    Find the minimum number of colors needed (chromatic number).
    Tries increasing k from 1 upward.

    Returns:
        min_colors : int
        coloring   : dict {node: color}
        steps      : steps from the successful coloring run
    """
    n = len(graph)
    for k in range(1, n + 1):
        coloring, solvable, steps, _ = solve_graph_coloring(graph, k)
        if solvable:
            return k, coloring, steps
    return n, {}, []
