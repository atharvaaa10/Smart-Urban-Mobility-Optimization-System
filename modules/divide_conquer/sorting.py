import copy

def merge_sort_wrapper(arr):
    stats = {"comparisons": 0, "steps": []}
    arr_copy = copy.deepcopy(arr)
    
    def merge(a, start, mid, end):
        left = a[start:mid+1]
        right = a[mid+1:end+1]
        i = j = 0
        k = start
        while i < len(left) and j < len(right):
            stats["comparisons"] += 1
            if left[i] <= right[j]:
                a[k] = left[i]
                i += 1
            else:
                a[k] = right[j]
                j += 1
            k += 1
        while i < len(left):
            a[k] = left[i]
            i += 1
            k += 1
        while j < len(right):
            a[k] = right[j]
            j += 1
            k += 1
            
        stats["steps"].append({
            "action": f"Merged elements from index {start} to {end}",
            "array_state": copy.deepcopy(a)
        })

    def merge_sort(a, start, end):
        if start < end:
            mid = (start + end) // 2
            merge_sort(a, start, mid)
            merge_sort(a, mid + 1, end)
            merge(a, start, mid, end)

    stats["steps"].append({"action": "Initial array", "array_state": copy.deepcopy(arr_copy)})
    
    # Run algorithm
    if len(arr_copy) > 1:
        merge_sort(arr_copy, 0, len(arr_copy) - 1)
    
    return arr_copy, stats["steps"], stats["comparisons"]


def quick_sort_wrapper(arr):
    stats = {"comparisons": 0, "steps": []}
    arr_copy = copy.deepcopy(arr)
    
    def partition(a, low, high):
        pivot = a[high]
        i = low - 1
        for j in range(low, high):
            stats["comparisons"] += 1
            if a[j] < pivot:
                i += 1
                a[i], a[j] = a[j], a[i]
        a[i+1], a[high] = a[high], a[i+1]
        
        stats["steps"].append({
            "action": f"Partitioned around pivot {pivot} at index {i+1}",
            "pivot_index": i+1,
            "pivot_value": pivot,
            "array_state": copy.deepcopy(a)
        })
        return i + 1

    def quick_sort(a, low, high):
        if low < high:
            pi = partition(a, low, high)
            quick_sort(a, low, pi - 1)
            quick_sort(a, pi + 1, high)

    stats["steps"].append({"action": "Initial array", "array_state": copy.deepcopy(arr_copy)})
    
    # Run algorithm
    if len(arr_copy) > 1:
        quick_sort(arr_copy, 0, len(arr_copy) - 1)
        
    return arr_copy, stats["steps"], stats["comparisons"]
