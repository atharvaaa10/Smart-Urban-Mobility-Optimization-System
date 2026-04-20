def binary_search_wrapper(arr, target):
    # Note: caller should ensure arr is sorted, or we just operate on it directly.
    stats = {"comparisons": 0, "steps": []}
    
    low = 0
    high = len(arr) - 1
    found_idx = -1
    
    while low <= high:
        mid = (low + high) // 2
        stats["comparisons"] += 1
        current_val = arr[mid]
        
        step_info = {
            "low": low,
            "high": high,
            "mid": mid,
            "mid_value": current_val,
            "target": target
        }
        
        if current_val == target:
            step_info["action"] = f"Found target {target} at index {mid}"
            stats["steps"].append(step_info)
            found_idx = mid
            break
        elif current_val < target:
            stats["comparisons"] += 1
            step_info["action"] = f"Target {target} > mid {current_val}, updating low bounds."
            stats["steps"].append(step_info)
            low = mid + 1
        else:
            stats["comparisons"] += 1
            step_info["action"] = f"Target {target} < mid {current_val}, updating high bounds."
            stats["steps"].append(step_info)
            high = mid - 1
            
    if found_idx == -1:
        stats["steps"].append({
            "action": f"Target {target} not found in array",
            "low": low,
            "high": high
        })
            
    return found_idx, stats["steps"], stats["comparisons"]
