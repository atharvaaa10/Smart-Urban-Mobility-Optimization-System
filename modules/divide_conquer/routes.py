from flask import Blueprint, request, jsonify
import time
from .sorting import merge_sort_wrapper, quick_sort_wrapper
from .searching import binary_search_wrapper

divide_conquer_bp = Blueprint('divide_conquer', __name__)

@divide_conquer_bp.route('/merge-sort', methods=['POST'])
def run_merge_sort():
    data = request.get_json()
    if not data or 'array' not in data:
        return jsonify({"error": "Missing 'array' in payload"}), 400
        
    arr = data['array']
    start_time = time.time()
    result, steps, comparisons = merge_sort_wrapper(arr)
    base_time = time.time() - start_time
    
    return jsonify({
        "result": result,
        "steps": steps,
        "comparisons": comparisons,
        "time": f"{base_time:.6f} seconds"
    })

@divide_conquer_bp.route('/quick-sort', methods=['POST'])
def run_quick_sort():
    data = request.get_json()
    if not data or 'array' not in data:
        return jsonify({"error": "Missing 'array' in payload"}), 400
        
    arr = data['array']
    start_time = time.time()
    result, steps, comparisons = quick_sort_wrapper(arr)
    base_time = time.time() - start_time
    
    return jsonify({
        "result": result,
        "steps": steps,
        "comparisons": comparisons,
        "time": f"{base_time:.6f} seconds"
    })

@divide_conquer_bp.route('/binary-search', methods=['POST'])
def run_binary_search():
    data = request.get_json()
    if not data or 'array' not in data or 'target' not in data:
        return jsonify({"error": "Missing 'array' or 'target' in payload"}), 400
        
    arr = data['array']
    target = data['target']
    
    start_time = time.time()
    result, steps, comparisons = binary_search_wrapper(arr, target)
    base_time = time.time() - start_time
    
    return jsonify({
        "result": result,
        "steps": steps,
        "comparisons": comparisons,
        "time": f"{base_time:.6f} seconds"
    })
