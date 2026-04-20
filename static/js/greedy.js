/* ════════════════════════════════════════════════════════════
   greedy.js — Fractional Knapsack & Job Scheduling
════════════════════════════════════════════════════════════ */

/* ── Read items from dynamic table ─────────────────────────── */
function readGreedyItems() {
  const rows = document.querySelectorAll('#g-items-body tr');
  return Array.from(rows).map((row, i) => {
    const inputs = row.querySelectorAll('.tbl-input');
    const w = parseFloat(inputs[0].value);
    const v = parseFloat(inputs[1].value);
    if (isNaN(w) || w <= 0) throw new Error(`Row ${i+1}: weight must be a positive number`);
    if (isNaN(v) || v < 0)  throw new Error(`Row ${i+1}: value must be a non-negative number`);
    return { id: row.cells[0].textContent.trim(), weight: w, value: v };
  });
}

/* ── Fractional Knapsack ─────────────────────────────────────── */
document.getElementById('run-greedy-knapsack').addEventListener('click', async function () {
  const btn = this;
  try {
    const items    = readGreedyItems();
    const capacity = parseFloat(document.getElementById('g-capacity').value);
    if (isNaN(capacity) || capacity <= 0) throw new Error('Capacity must be a positive number');
    if (items.length === 0) throw new Error('Add at least one item');

    setLoading(btn, true);
    const data = await apiFetch('/greedy/knapsack', { items, capacity });

    const rows = data.selected_items.map(item => `
      <tr>
        <td>${item.id}</td>
        <td>${item.weight_taken.toFixed(2)}</td>
        <td>${item.value_added.toFixed(2)}</td>
        <td>${(item.fraction * 100).toFixed(1)}%</td>
      </tr>`).join('');

    const html = `
      <div class="result-card success">
        <div class="result-title">💡 Fractional Knapsack — Result</div>
        <div class="result-meta">
          ${metaBadge('Total Value', data.total_value.toFixed(2), 'var(--green)')}
          ${metaBadge('Capacity Used', capacity, 'var(--cyan)')}
          ${metaBadge('Items Selected', data.selected_items.length, 'var(--amber)')}
          ${metaBadge('Time', data.time, 'var(--text-2)')}
        </div>
        <div class="dynamic-table-wrap">
          <table class="dynamic-table">
            <thead><tr><th>Item</th><th>Weight Taken</th><th>Value Added</th><th>Fraction</th></tr></thead>
            <tbody>${rows}</tbody>
          </table>
        </div>
      </div>`;
    showResult('g-knapsack-result', html);
    toast('Knapsack solved!', 'success');
  } catch (e) {
    showResult('g-knapsack-result', errorCard(e.message));
    toast(e.message, 'error');
  } finally {
    setLoading(btn, false);
  }
});

/* ── Job Scheduling ─────────────────────────────────────────── */
document.getElementById('run-job-scheduling').addEventListener('click', async function () {
  const btn = this;
  try {
    const rows = document.querySelectorAll('#g-jobs-body tr');
    if (rows.length === 0) throw new Error('Add at least one job');

    const jobs = Array.from(rows).map((row, i) => {
      const inputs = row.querySelectorAll('.tbl-input');
      const deadline = parseInt(inputs[0].value, 10);
      const profit   = parseInt(inputs[1].value, 10);
      if (isNaN(deadline) || deadline < 1) throw new Error(`Row ${i+1}: deadline must be ≥ 1`);
      if (isNaN(profit)   || profit < 0)  throw new Error(`Row ${i+1}: profit must be ≥ 0`);
      return { id: row.cells[0].textContent.trim(), deadline, profit };
    });

    setLoading(btn, true);
    const data = await apiFetch('/greedy/job-scheduling', { jobs });

    const jobRows = data.selected_jobs.map(j => `
      <tr>
        <td>${j.id ?? j}</td>
        <td>${j.deadline ?? '—'}</td>
        <td>${j.profit ?? '—'}</td>
      </tr>`).join('');

    const html = `
      <div class="result-card success">
        <div class="result-title">📅 Job Scheduling — Result</div>
        <div class="result-meta">
          ${metaBadge('Total Profit', data.total_profit, 'var(--green)')}
          ${metaBadge('Jobs Scheduled', data.selected_jobs.length, 'var(--cyan)')}
          ${metaBadge('Time', data.time, 'var(--text-2)')}
        </div>
        <div class="dynamic-table-wrap">
          <table class="dynamic-table">
            <thead><tr><th>Job ID</th><th>Deadline</th><th>Profit</th></tr></thead>
            <tbody>${jobRows || '<tr><td colspan="3" style="color:var(--text-3);text-align:center">No jobs scheduled</td></tr>'}</tbody>
          </table>
        </div>
      </div>`;
    showResult('g-jobs-result', html);
    toast('Jobs scheduled!', 'success');
  } catch (e) {
    showResult('g-jobs-result', errorCard(e.message));
    toast(e.message, 'error');
  } finally {
    setLoading(btn, false);
  }
});
