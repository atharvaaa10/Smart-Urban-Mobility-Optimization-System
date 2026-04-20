from flask import Blueprint, request, jsonify
import time
from .job_scheduling import solve_job_scheduling
from .knapsack import solve_fractional_knapsack

greedy_bp = Blueprint('greedy', __name__)

@greedy_bp.route('/job-scheduling', methods=['POST'])
def run_job_scheduling():
    data = request.get_json()
    if not data or 'jobs' not in data:
        return jsonify({"error": "Missing 'jobs' in payload"}), 400
        
    jobs = data['jobs']
    # Example jobs: [{"id": 1, "deadline": 2, "profit": 100}, ...]
    
    start_time = time.time()
    selected_jobs, total_profit, steps = solve_job_scheduling(jobs)
    time_taken = time.time() - start_time
    
    return jsonify({
        "selected_jobs": selected_jobs,
        "total_profit": total_profit,
        "steps": steps,
        "time": f"{time_taken:.6f} seconds"
    })

@greedy_bp.route('/knapsack', methods=['POST'])
def run_knapsack():
    data = request.get_json()
    if not data or 'items' not in data or 'capacity' not in data:
        return jsonify({"error": "Missing 'items' or 'capacity' in payload"}), 400
        
    items = data['items']
    capacity = data['capacity']
    # Example items: [{"id": "A", "weight": 10, "value": 60}, ...]
    
    start_time = time.time()
    selected_items, total_value, steps = solve_fractional_knapsack(items, capacity)
    time_taken = time.time() - start_time
    
    return jsonify({
        "selected_items": selected_items,
        "total_value": total_value,
        "steps": steps,
        "time": f"{time_taken:.6f} seconds"
    })
