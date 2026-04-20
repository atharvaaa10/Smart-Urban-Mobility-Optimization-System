def solve_job_scheduling(jobs):
    # jobs is a list of dicts: [{"id": 1, "deadline": 2, "profit": 100}, ...]
    steps = []
    
    # Sort by descending profit
    sorted_jobs = sorted(jobs, key=lambda x: x['profit'], reverse=True)
    
    steps.append({
        "action": "Sorted jobs by profit in descending order",
        "state": sorted_jobs
    })
    
    if not sorted_jobs:
        return [], 0, steps
        
    max_deadline = max(job['deadline'] for job in sorted_jobs)
    
    # Time slots from 1 to max_deadline
    # slot[i] will store job id or None
    slots = [None] * (max_deadline + 1)
    
    selected_jobs = []
    total_profit = 0
    
    for job in sorted_jobs:
        # Find a free slot for this job (starts from min(deadline, max_deadline) down to 1)
        start_slot = min(job['deadline'], max_deadline)
        scheduled = False
        
        for j in range(start_slot, 0, -1):
            if slots[j] is None:
                slots[j] = job['id']
                selected_jobs.append(job)
                total_profit += job['profit']
                scheduled = True
                
                steps.append({
                    "action": f"Scheduled job {job['id']} at time slot {j}. Profit added: {job['profit']}",
                    "job": job,
                    "slot": j,
                    "slots_state": slots[1:]
                })
                break
                
        if not scheduled:
            steps.append({
                "action": f"Could not schedule job {job['id']} (deadline: {job['deadline']}, profit: {job['profit']}) - no available slots",
                "job": job
            })

    # Optional: order the selected jobs by time slot
    selected_jobs.sort(key=lambda x: slots.index(x['id']))

    return selected_jobs, total_profit, steps
