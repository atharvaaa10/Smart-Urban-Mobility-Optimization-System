import math

def solve_tsp(dist_matrix):
    """
    Travelling Salesman Problem using DP + Bitmask (Held-Karp algorithm).
    dist_matrix: 2D list where dist_matrix[i][j] = distance from city i to city j.
                 Use float('inf') or a large number for no direct path.
    Returns: optimal_path (list of city indices), min_cost, dp_memo (serializable)
    """
    n = len(dist_matrix)
    if n == 0:
        return [], 0, {}
    if n == 1:
        return [0], 0, {}

    INF = float('inf')
    ALL_VISITED = (1 << n) - 1  # bitmask with all cities visited

    # dp[mask][i] = min cost to reach city i having visited cities in mask
    dp = [[INF] * n for _ in range(1 << n)]
    parent = [[-1] * n for _ in range(1 << n)]

    # Start from city 0
    dp[1][0] = 0

    for mask in range(1 << n):
        for u in range(n):
            if dp[mask][u] == INF:
                continue
            if not (mask >> u & 1):
                continue  # u is not in the current visited set
            # Try to go to each unvisited city
            for v in range(n):
                if mask >> v & 1:
                    continue  # v already visited
                new_mask = mask | (1 << v)
                new_cost = dp[mask][u] + dist_matrix[u][v]
                if new_cost < dp[new_mask][v]:
                    dp[new_mask][v] = new_cost
                    parent[new_mask][v] = u

    # Find the minimum cost to return to start (city 0)
    min_cost = INF
    last_city = -1
    for u in range(1, n):
        if dist_matrix[u][0] == INF:
            continue
        cost = dp[ALL_VISITED][u] + dist_matrix[u][0]
        if cost < min_cost:
            min_cost = cost
            last_city = u

    # Reconstruct path
    path = []
    if last_city != -1:
        mask = ALL_VISITED
        cur = last_city
        while cur != -1:
            path.append(cur)
            prev = parent[mask][cur]
            mask = mask ^ (1 << cur)
            cur = prev
        path.reverse()
        path.append(0)  # return to start
    else:
        min_cost = 0
        path = [0]

    # Serialize dp memo as {mask_binary: costs_per_city} for JSON output (limited to readable size)
    dp_memo = {}
    for mask in range(1 << n):
        key = format(mask, f'0{n}b')
        dp_memo[key] = [
            dp[mask][city] if dp[mask][city] != INF else "INF"
            for city in range(n)
        ]

    return path, min_cost if min_cost != INF else -1, dp_memo
