/* ════════════════════════════════════════════════════════════
   simulation.js — Urban Mobility Integration Engine (Phase 9)
════════════════════════════════════════════════════════════ */

let simReqCounter = 3;
document.getElementById('sim-add-req').addEventListener('click', () => {
    const id = `R${simReqCounter++}`;
    const tbody = document.getElementById('sim-req-body');
    const tr = document.createElement('tr');
    tr.innerHTML = `
        <td>${id}</td>
        <td><input class="tbl-input" style="width:40px" value="A"/></td>
        <td><input class="tbl-input" style="width:40px" value="C"/></td>
        <td><input class="tbl-input" style="width:40px" value="50"/></td>
        <td><button class="tbl-del" onclick="removeRow(this)">×</button></td>
    `;
    tbody.appendChild(tr);
});

document.getElementById('run-simulation').addEventListener('click', async function() {
    const btn = this;
    try {
        const graph = JSON.parse(document.getElementById('sim-graph').value);
        const vehicles = JSON.parse(document.getElementById('sim-vehicles').value);
        const maxDist = parseFloat(document.getElementById('sim-constraints').value);
        
        // Parse requests from table
        const reqRows = document.querySelectorAll('#sim-req-body tr');
        const requests = Array.from(reqRows).map(row => {
            const inputs = row.querySelectorAll('.tbl-input');
            return {
                id: row.cells[0].textContent.trim(),
                pickup: inputs[0].value.trim(),
                dropoff: inputs[1].value.trim(),
                profit: parseFloat(inputs[2].value)
            };
        });

        if (requests.length === 0) throw new Error("Add at least one delivery request");

        setLoading(btn, true);
        toast("Running Integrated Simulation...", "info");
        
        const data = await apiFetch('/simulation/run', {
            graph,
            requests,
            vehicles,
            constraints: { max_distance: maxDist }
        });

        renderSimulationResults(data);
        toast("Simulation complete!", "success");

    } catch (e) {
        showResult('sim-result', errorCard(e.message));
        toast(e.message, "error");
    } finally {
        setLoading(btn, false);
    }
});

function renderSimulationResults(data) {
    const logHtml = data.logs.map(log => `<li>${log}</li>`).join('');
    
    const vehicleCards = data.results.map(res => {
        const routeHtml = renderPath(res.route);
        return `
            <div class="glass-card" style="margin-bottom:12px;border-left:4px solid ${res.status.includes('Fallback') ? 'var(--amber)' : 'var(--green)'}">
                <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px">
                    <h4 style="color:var(--text)">🚙 Vehicle ${res.vehicle_id}</h4>
                    <span class="badge-pill" style="background:${res.status.includes('Fallback') ? 'var(--amber)22' : 'var(--green)22'}; color:${res.status.includes('Fallback') ? 'var(--amber)' : 'var(--green)'}">
                        ${res.status}
                    </span>
                </div>
                <div class="result-meta">
                    ${metaBadge('Tasks', res.requests.join(', '), 'var(--cyan)')}
                    ${metaBadge('Trip Cost', res.cost.toFixed(2), 'var(--accent)')}
                </div>
                <p style="font-size:0.75rem;color:var(--text-2);margin-bottom:8px">Optimized Sequence</p>
                <div class="path-display">${routeHtml}</div>
            </div>
        `;
    }).join('');

    const html = `
        <div class="result-card success">
            <div class="result-title">🏙️ Urban Mobility Simulation Report</div>
            <div class="result-meta">
                ${metaBadge('Total System Cost', data.total_cost.toFixed(2), 'var(--green)')}
                ${metaBadge('Compute Time', data.time, 'var(--text-3)')}
            </div>

            <div class="two-col" style="margin-top:20px">
                <div>
                   <h3 class="card-title">Vehicle Deployment</h3>
                   ${vehicleCards || '<p style="color:var(--text-3)">No vehicles deployed</p>'}
                </div>
                <div>
                    <h3 class="card-title">Integration Execution Log</h3>
                    <ul class="info-list" style="font-size:0.8rem;color:var(--text-2);line-height:1.8">
                        ${logHtml}
                    </ul>
                </div>
            </div>
        </div>
    `;
    
    showResult('sim-result', html);
}
