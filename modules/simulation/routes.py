from flask import Blueprint, request, jsonify
from .engine import run_urban_simulation

simulation_bp = Blueprint('simulation', __name__)

@simulation_bp.route('/run', methods=['POST'])
def run_simulation():
    data = request.get_json()
    
    # Required inputs
    graph    = data.get('graph')
    requests = data.get('requests')
    vehicles = data.get('vehicles')
    constraints = data.get('constraints')
    
    if not graph or not requests or not vehicles:
        return jsonify({"error": "Missing required simulation data (graph, requests, or vehicles)"}), 400
        
    try:
        result = run_urban_simulation(graph, requests, vehicles, constraints)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
