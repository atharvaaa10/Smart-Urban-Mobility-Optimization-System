from collections import deque


def bfs(graph, start):
    """
    Performs Breadth-First Search (BFS) on a graph.

    Args:
        graph (dict): Adjacency list representation of the graph {node: [neighbors]}.
        start (str): The node to start the traversal from.

    Returns:
        tuple: (traversal_order, edges_traversed)
    """
    """
    Breadth-First Search on an adjacency list graph.
    graph: dict {node: [neighbor, ...]}
    Returns: traversal order (list), visited edges (list of tuples)
    """
    visited = set()
    queue = deque([start])
    visited.add(start)
    traversal = []
    edges_traversed = []

    while queue:
        node = queue.popleft()
        traversal.append(node)
        neighbors = sorted(graph.get(node, []))  # sorted for determinism
        for neighbor in neighbors:
            if neighbor not in visited:
                visited.add(neighbor)
                edges_traversed.append({"from": node, "to": neighbor})
                queue.append(neighbor)

    return traversal, edges_traversed


def dfs(graph, start):
    """
    Performs Depth-First Search (DFS) on a graph.

    Args:
        graph (dict): Adjacency list representation of the graph {node: [neighbors]}.
        start (str): The node to start the traversal from.

    Returns:
        tuple: (traversal_order, edges_traversed)
    """
    """
    Depth-First Search (iterative) on an adjacency list graph.
    graph: dict {node: [neighbor, ...]}
    Returns: traversal order (list), visited edges (list of tuples)
    """
    visited = set()
    stack = [start]
    traversal = []
    edges_traversed = []
    parent = {start: None}

    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        traversal.append(node)
        neighbors = sorted(graph.get(node, []), reverse=True)  # reverse for left-to-right DFS
        for neighbor in neighbors:
            if neighbor not in visited:
                if neighbor not in parent:
                    parent[neighbor] = node
                    edges_traversed.append({"from": node, "to": neighbor})
                stack.append(neighbor)

    return traversal, edges_traversed
