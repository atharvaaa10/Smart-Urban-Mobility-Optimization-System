def solve_fractional_knapsack(items, capacity):
    """
    Solves the Fractional Knapsack problem using a Greedy approach.

    Args:
        items (list): List of dicts [{"id": str, "weight": float, "value": float}].
        capacity (float): Maximum weight capacity of the knapsack.

    Returns:
        tuple: (selected_items, total_value, steps)
    """
    steps = []
    
    # Add ratio
    items_with_ratio = []
    for item in items:
        ratio = item['value'] / item['weight'] if item['weight'] > 0 else 0
        enriched = dict(item)
        enriched['ratio'] = ratio
        items_with_ratio.append(enriched)
        
    # Sort by ratio descending
    sorted_items = sorted(items_with_ratio, key=lambda x: x['ratio'], reverse=True)
    
    steps.append({
        "action": "Calculated value/weight ratios and sorted items in descending order",
        "state": sorted_items
    })
    
    total_value = 0.0
    current_capacity = capacity
    selected_items = []
    
    for item in sorted_items:
        if current_capacity <= 0:
            steps.append({
                "action": f"Knapsack is full. Ignored item {item['id']}.",
                "item": item
            })
            continue
            
        if item['weight'] <= current_capacity:
            # Take whole item
            current_capacity -= item['weight']
            total_value += item['value']
            
            taken_info = {
                "id": item['id'],
                "fraction": 1.0,
                "weight_taken": item['weight'],
                "value_added": item['value']
            }
            selected_items.append(taken_info)
            
            steps.append({
                "action": f"Took whole item {item['id']}. Weight: {item['weight']}, Value: {item['value']}",
                "remaining_capacity": current_capacity,
                "item_taken": taken_info
            })
        else:
            # Take fraction
            fraction = current_capacity / item['weight']
            value_added = item['value'] * fraction
            total_value += value_added
            
            taken_info = {
                "id": item['id'],
                "fraction": fraction,
                "weight_taken": current_capacity,
                "value_added": value_added
            }
            selected_items.append(taken_info)
            
            steps.append({
                "action": f"Took {fraction*100:.2f}% of item {item['id']}. Weight taken: {current_capacity}, Value added: {value_added}",
                "remaining_capacity": 0,
                "item_taken": taken_info
            })
            current_capacity = 0
            
    return selected_items, total_value, steps
