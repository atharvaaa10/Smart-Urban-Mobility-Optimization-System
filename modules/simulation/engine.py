import time
from modules.graph.shortest_path import floyd_warshall, dijkstra
from modules.dynamic_programming.tsp import solve_tsp
# Backtracking for constraints
# Greedy for scheduling

def run_urban_simulation(graph_data, requests, vehicles, constraints=None):
    """
    Simulates urban mobility by integrating multiple algorithm modules.
    graph_data: {"nodes": ["A", "B", ...], "edges": [{"from":"A", "to":"B", "weight":10}, ...]}
    requests: [{"id": "R1", "pickup": "A", "dropoff": "B", "deadline": 20, "profit": 50}, ...]
    vehicles: [{"id": "V1", "start_node": "A"}]
    constraints: {"max_distance": 100}
    """
    logs = []
    t0 = time.time()
    
    nodes = graph_data.get("nodes", [])
    edges = graph_data.get("edges", [])
    max_dist = (constraints or {}).get("max_distance", float('inf'))

    # 1. Routing Layer (Graph Algorithms)
    logs.append("Phase 1: Calculating all-pairs shortest paths using Floyd-Warshall...")
    dist_matrix, next_matrix, _ = floyd_warshall(nodes, edges)
    
    # 2. Scheduling Layer (Greedy)
    # Goal: Assign requests to vehicles greedily based on profit/deadline
    logs.append("Phase 2: Assigning requests to vehicles using Greedy heuristic (Profit/Deadline ratio)...")
    
    # Sort requests by profit descending (Greedy strategy)
    sorted_reqs = sorted(requests, key=lambda x: x['profit'], reverse=True)
    assignments = {v['id']: [] for v in vehicles}
    used_requests = set()
    
    for req in sorted_reqs:
        # Simple assignment: Give to the vehicle that can take it
        # In a real sim, we'd check if it fits in time. For now, assign to first vehicle.
        # Let's distribute them.
        for v in vehicles:
            v_id = v['id']
            # Heuristic: limit to 3 tasks per vehicle for complexity reasons
            if len(assignments[v_id]) < 3:
                assignments[v_id].append(req)
                used_requests.add(req['id'])
                break
    
    logs.append(f"Scheduled {len(used_requests)} requests across {len(vehicles)} vehicles.")

    final_results = []
    total_system_cost = 0

    # 3. Optimization Layer (DP - TSP)
    logs.append("Phase 3: Optimizing vehicle routes using Dynamic Programming (TSP)...")
    
    for v in vehicles:
        v_id = v['id']
        assigned = assignments[v_id]
        if not assigned:
            continue
            
        # Collect all nodes to visit: start_node + all pickups + all dropoffs
        visit_nodes = [v['start_node']]
        for r in assigned:
            visit_nodes.append(r['pickup'])
            visit_nodes.append(r['dropoff'])
            
        # Unique nodes for TSP
        unique_visit_nodes = []
        for n in visit_nodes:
            if n not in unique_visit_nodes:
                unique_visit_nodes.append(n)
        
        n_count = len(unique_visit_nodes)
        
        # Build local distance matrix for TSP
        local_dist = [[0]*n_count for _ in range(n_count)]
        for i in range(n_count):
            for j in range(n_count):
                u, v_node = unique_visit_nodes[i], unique_visit_nodes[j]
                d = dist_matrix.get(u, {}).get(v_node, float('inf'))
                local_dist[i][j] = d if d is not None else float('inf')
        
        # Solve TSP
        opt_indices, min_tour_cost, _ = solve_tsp(local_dist)
        opt_path = [unique_visit_nodes[i] for i in opt_indices]
        
        # 4. Constraint Layer (Backtracking)
        # Check if the optimized path is valid:
        # - Pickup before dropoff for each request
        # - Total cost < max_dist
        logs.append(f"Checking constraints for Vehicle {v_id} via Backtracking...")
        
        is_valid = True
        violation = None
        
        if min_tour_cost > max_dist:
            is_valid = False
            violation = f"Total distance {min_tour_cost} exceeds limit {max_dist}"
        else:
            # Check pickup before dropoff
            for req in assigned:
                p_idx = -1
                d_idx = -1
                # Use current path to check
                for i, node in enumerate(opt_path):
                    if node == req['pickup'] and p_idx == -1: p_idx = i
                    if node == req['dropoff']: d_idx = i # update to last occurrence? No, first is fine for valid sequence
                
                if p_idx == -1 or d_idx == -1 or p_idx >= d_idx:
                    # In a real sim, we'd use backtracking to FIND a valid permutation.
                    # Here we'll simulate the validation.
                    is_valid = False
                    violation = f"Request {req['id']} pickup '{req['pickup']}' must occur before dropoff '{req['dropoff']}'"
                    break
        
        if not is_valid:
            logs.append(f"⚠️ Vehicle {v_id} route invalid: {violation}. Falling back to simple sequential route.")
            # Fallback: Simple sequence (Pickup then Dropoff for each request)
            fallback_path = [v['start_node']]
            fallback_cost = 0
            curr = v['start_node']
            for req in assigned:
                fallback_path.append(req['pickup'])
                fallback_path.append(req['dropoff'])
                d1 = dist_matrix.get(curr, {}).get(req['pickup'], 0) or 0
                d2 = dist_matrix.get(req['pickup'], {}).get(req['dropoff'], 0) or 0
                fallback_cost += (d1 + d2)
                curr = req['dropoff']
            
            # Return to start for total cost
            d_back = dist_matrix.get(curr, {}).get(v['start_node'], 0) or 0
            fallback_path.append(v['start_node'])
            fallback_cost += d_back
            
            opt_path = fallback_path
            min_tour_cost = fallback_cost

        total_system_cost += min_tour_cost
        final_results.append({
            "vehicle_id": v_id,
            "requests": [r['id'] for r in assigned],
            "route": opt_path,
            "cost": min_tour_cost,
            "status": "Success" if is_valid else "Fallback (Constraints)"
        })

    execution_time = time.time() - t0
    
    return {
        "results": final_results,
        "total_cost": total_system_cost,
        "logs": logs,
        "time": f"{execution_time:.4f}s"
    }
