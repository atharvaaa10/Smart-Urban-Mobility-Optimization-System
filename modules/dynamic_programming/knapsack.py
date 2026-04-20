def solve_01_knapsack(items, capacity):
    """
    0/1 Knapsack using bottom-up tabulation.
    items: list of dicts [{"id": "A", "weight": 2, "value": 6}, ...]
    capacity: int
    Returns: selected_items, max_value, dp_table
    """
    n = len(items)
    
    # Build DP table: (n+1) x (capacity+1)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        item = items[i - 1]
        w = item['weight']
        v = item['value']
        for c in range(capacity + 1):
            # Don't include item i
            dp[i][c] = dp[i - 1][c]
            # Include item i if it fits
            if w <= c:
                include_val = dp[i - 1][c - w] + v
                if include_val > dp[i][c]:
                    dp[i][c] = include_val

    # Backtrack to find selected items
    selected_items = []
    c = capacity
    for i in range(n, 0, -1):
        if dp[i][c] != dp[i - 1][c]:
            selected_items.append(items[i - 1])
            c -= items[i - 1]['weight']

    selected_items.reverse()
    max_value = dp[n][capacity]

    # Format dp_table as list of lists for JSON response
    return selected_items, max_value, dp
