/* ════════════════════════════════════════════════════════════
   dynamic_programming.js — 0/1 Knapsack, LCS, TSP Held-Karp
════════════════════════════════════════════════════════════ */

/* ── Read DP items from dynamic table ───────────────────────── */
function readDpItems() {
  const rows = document.querySelectorAll('#dp-items-body tr');
  return Array.from(rows).map((row, i) => {
    const inputs = row.querySelectorAll('.tbl-input');
    const w = parseInt(inputs[0].value, 10);
    const v = parseInt(inputs[1].value, 10);
    if (isNaN(w) || w <= 0) throw new Error(`Row ${i+1}: weight must be a positive integer`);
    if (isNaN(v) || v < 0)  throw new Error(`Row ${i+1}: value must be non-negative`);
    return { id: row.cells[0].textContent.trim(), weight: w, value: v };
  });
}

/* ── 0/1 Knapsack ───────────────────────────────────────────── */
document.getElementById('run-dp-knapsack').addEventListener('click', async function () {
  const btn = this;
  try {
    const items    = readDpItems();
    const capacity = parseInt(document.getElementById('dp-capacity').value, 10);
    if (isNaN(capacity) || capacity < 1) throw new Error('Capacity must be a positive integer');
    if (items.length === 0) throw new Error('Add at least one item');

    setLoading(btn, true);
    const data = await apiFetch('/dp/knapsack', { items, capacity });

    const selIds = new Set(data.selected_items.map(i => i.id));
    const itemRows = items.map(item => `
      <tr>
        <td>${item.id}</td>
        <td>${item.weight}</td>
        <td>${item.value}</td>
        <td>${selIds.has(item.id)
          ? '<span style="color:var(--green);font-weight:600">✓ Selected</span>'
          : '<span style="color:var(--text-3)">—</span>'}</td>
      </tr>`).join('');

    const html = `
      <div class="result-card success">
        <div class="result-title">🧠 0/1 Knapsack — Optimal Solution</div>
        <div class="result-meta">
          ${metaBadge('Max Value', data.max_value, 'var(--green)')}
          ${metaBadge('Items Selected', data.selected_items.length, 'var(--cyan)')}
          ${metaBadge('Capacity', capacity, 'var(--amber)')}
          ${metaBadge('Time', data.time, 'var(--text-2)')}
        </div>
        <div class="dynamic-table-wrap">
          <table class="dynamic-table">
            <thead><tr><th>Item</th><th>Weight</th><th>Value</th><th>Status</th></tr></thead>
            <tbody>${itemRows}</tbody>
          </table>
        </div>
        <p style="font-size:0.72rem;color:var(--text-3);margin-top:10px">
          DP table computed with O(n·W) = O(${items.length}·${capacity}) = O(${items.length * capacity}) entries
        </p>
      </div>`;
    showResult('dp-knapsack-result', html);
    toast('0/1 Knapsack solved!', 'success');
  } catch (e) {
    showResult('dp-knapsack-result', errorCard(e.message));
    toast(e.message, 'error');
  } finally {
    setLoading(btn, false);
  }
});

/* ── LCS ────────────────────────────────────────────────────── */
document.getElementById('run-lcs').addEventListener('click', async function () {
  const btn = this;
  try {
    const s1 = document.getElementById('lcs-s1').value.trim();
    const s2 = document.getElementById('lcs-s2').value.trim();
    if (!s1) throw new Error('String 1 cannot be empty');
    if (!s2) throw new Error('String 2 cannot be empty');

    setLoading(btn, true);
    const data = await apiFetch('/dp/lcs', { s1, s2 });

    const lcs = data.lcs_string;
    const lcsSet = new Set(lcs.split(''));

    // Highlight LCS characters in s1
    function highlightLCS(str, lcsStr) {
      let li = 0;
      return str.split('').map(ch => {
        if (li < lcsStr.length && ch === lcsStr[li]) {
          li++;
          return `<span class="arr-cell highlight">${ch}</span>`;
        }
        return `<span class="arr-cell">${ch}</span>`;
      }).join('');
    }

    const html = `
      <div class="result-card success">
        <div class="result-title">🔗 Longest Common Subsequence</div>
        <div class="result-meta">
          ${metaBadge('LCS Length', data.lcs_length, 'var(--green)')}
          ${metaBadge('LCS', `"${lcs}"`, 'var(--cyan)')}
          ${metaBadge('Time', data.time, 'var(--text-2)')}
        </div>
        <div style="margin-bottom:10px">
          <p style="font-size:0.72rem;color:var(--text-2);margin-bottom:6px">String 1 — highlighted LCS characters</p>
          <div class="array-display">${highlightLCS(s1, lcs)}</div>
        </div>
        <div>
          <p style="font-size:0.72rem;color:var(--text-2);margin-bottom:6px">String 2 — highlighted LCS characters</p>
          <div class="array-display">${highlightLCS(s2, lcs)}</div>
        </div>
      </div>`;
    showResult('dp-lcs-result', html);
    toast(`LCS found: "${lcs}"`, 'success');
  } catch (e) {
    showResult('dp-lcs-result', errorCard(e.message));
    toast(e.message, 'error');
  } finally {
    setLoading(btn, false);
  }
});

/* ── TSP Held-Karp ──────────────────────────────────────────── */
document.getElementById('run-dp-tsp').addEventListener('click', async function () {
  const btn = this;
  try {
    const mat = parseMatrix(document.getElementById('dp-tsp-matrix').value);
    const n   = mat.length;
    if (n < 2)  throw new Error('Need at least 2 cities');
    if (n > 15) throw new Error('TSP DP is limited to 15 cities');
    mat.forEach((row, i) => {
      if (row.length !== n) throw new Error(`Row ${i+1} has ${row.length} values, expected ${n}`);
    });

    // Replace 0 diagonal with infinity for the API
    const matrix = mat.map((row, i) => row.map((v, j) => (i === j ? null : v)));

    setLoading(btn, true);
    const data = await apiFetch('/dp/tsp', { distance_matrix: matrix });

    const pathHtml = renderPath(data.optimal_path.map(i => `City ${i}`));

    const html = `
      <div class="result-card success">
        <div class="result-title">🗺️ TSP — Held-Karp DP Solution</div>
        <div class="result-meta">
          ${metaBadge('Min Cost', data.min_cost, 'var(--green)')}
          ${metaBadge('Cities', n, 'var(--cyan)')}
          ${metaBadge('Time', data.time, 'var(--text-2)')}
        </div>
        <p style="font-size:0.72rem;color:var(--text-2);margin-bottom:8px">Optimal Tour</p>
        <div class="path-display">${pathHtml}</div>
        <p style="font-size:0.68rem;color:var(--text-3);margin-top:10px">
          Complexity: O(2ⁿ·n²) = O(${Math.pow(2,n)}·${n*n}) states
        </p>
      </div>`;
    showResult('dp-tsp-result', html);
    toast(`Optimal cost: ${data.min_cost}`, 'success');
  } catch (e) {
    showResult('dp-tsp-result', errorCard(e.message));
    toast(e.message, 'error');
  } finally {
    setLoading(btn, false);
  }
});
