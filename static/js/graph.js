/* ════════════════════════════════════════════════════════════
   graph.js — BFS, DFS, Dijkstra, Floyd-Warshall, Prim, Kruskal
════════════════════════════════════════════════════════════ */

/* ── BFS ────────────────────────────────────────────────────── */
document.getElementById('run-bfs').addEventListener('click', async function () {
  const btn = this;
  try {
    const graph = JSON.parse(document.getElementById('trav-graph').value);
    const start = document.getElementById('trav-start').value.trim();
    if (!start) throw new Error('Start node is required');

    setLoading(btn, true);
    const data = await apiFetch('/graph/bfs', { graph, start });
    showResult('trav-result', renderTraversalResult('🌊 BFS', data, start));
    toast('BFS complete', 'success');
  } catch (e) {
    showResult('trav-result', errorCard(e.message));
    toast(e.message, 'error');
  } finally {
    setLoading(btn, false);
  }
});

/* ── DFS ────────────────────────────────────────────────────── */
document.getElementById('run-dfs').addEventListener('click', async function () {
  const btn = this;
  try {
    const graph = JSON.parse(document.getElementById('trav-graph').value);
    const start = document.getElementById('trav-start').value.trim();
    if (!start) throw new Error('Start node is required');

    setLoading(btn, true);
    const data = await apiFetch('/graph/dfs', { graph, start });
    showResult('trav-result', renderTraversalResult('🌀 DFS', data, start));
    toast('DFS complete', 'success');
  } catch (e) {
    showResult('trav-result', errorCard(e.message));
    toast(e.message, 'error');
  } finally {
    setLoading(btn, false);
  }
});

function renderTraversalResult(label, data, start) {
  const traversal = data.traversal || [];
  const edges     = data.edges_traversed || [];

  const edgeList = edges.map(e =>
    `<div class="meta-badge">${e.from} <span>→</span> ${e.to}</div>`
  ).join('');

  return `
    <div class="result-card success">
      <div class="result-title">${label} Traversal from "${start}"</div>
      <div class="result-meta">
        ${metaBadge('Nodes Visited', traversal.length)}
        ${metaBadge('Edges Traversed', edges.length, 'var(--amber)')}
        ${metaBadge('Time', data.time, 'var(--text-2)')}
      </div>
      <p style="font-size:0.72rem;color:var(--text-2);margin-bottom:8px">Traversal Order</p>
      <div class="path-display">${renderPath(traversal)}</div>
      <p style="font-size:0.72rem;color:var(--text-2);margin:12px 0 8px">Tree Edges</p>
      <div class="result-meta" style="flex-wrap:wrap;gap:6px">${edgeList || '<span style="color:var(--text-3)">None</span>'}</div>
    </div>`;
}

/* ── Dijkstra ───────────────────────────────────────────────── */
document.getElementById('run-dijkstra').addEventListener('click', async function () {
  const btn = this;
  try {
    const raw   = JSON.parse(document.getElementById('dijk-graph').value);
    const start = document.getElementById('dijk-start').value.trim();
    const end   = document.getElementById('dijk-end').value.trim() || undefined;
    if (!start) throw new Error('Start node is required');

    // Convert [[neighbor, weight]] arrays to tuples
    const graph = {};
    for (const [node, edges] of Object.entries(raw)) {
      graph[node] = edges.map(e => Array.isArray(e) ? e : [e[0], e[1]]);
    }

    setLoading(btn, true);
    const data = await apiFetch('/graph/dijkstra', { graph, start, end });

    const distRows = Object.entries(data.distances).map(([node, dist]) => `
      <tr>
        <td>${node}</td>
        <td style="color:${dist === null ? 'var(--text-3)' : 'var(--cyan)'}">${dist === null ? '∞' : dist}</td>
        <td>${node === start ? '<span style="color:var(--green)">Source</span>' : ''}</td>
      </tr>`).join('');

    const pathHtml = data.path && data.path.length
      ? renderPath(data.path)
      : `<span style="color:var(--text-3)">No path (end node not specified)</span>`;

    const html = `
      <div class="result-card success">
        <div class="result-title">📍 Dijkstra's Shortest Paths from "${start}"</div>
        <div class="result-meta">
          ${metaBadge('Source', start, 'var(--accent)')}
          ${end ? metaBadge('Destination', end, 'var(--cyan)') : ''}
          ${data.path && data.path.length ? metaBadge('Path Cost', data.distances[end], 'var(--green)') : ''}
          ${metaBadge('Time', data.time, 'var(--text-2)')}
        </div>
        ${data.path && data.path.length ? `
          <p style="font-size:0.72rem;color:var(--text-2);margin-bottom:8px">Shortest Path</p>
          <div class="path-display">${pathHtml}</div>` : ''}
        <p style="font-size:0.72rem;color:var(--text-2);margin:12px 0 8px">All Distances</p>
        <div class="dynamic-table-wrap">
          <table class="dynamic-table">
            <thead><tr><th>Node</th><th>Distance from "${start}"</th><th></th></tr></thead>
            <tbody>${distRows}</tbody>
          </table>
        </div>
      </div>`;
    showResult('dijk-result', html);
    toast('Dijkstra complete', 'success');
  } catch (e) {
    showResult('dijk-result', errorCard(e.message));
    toast(e.message, 'error');
  } finally {
    setLoading(btn, false);
  }
});

/* ── Floyd-Warshall ─────────────────────────────────────────── */
document.getElementById('run-fw').addEventListener('click', async function () {
  const btn = this;
  try {
    const nodes = document.getElementById('fw-nodes').value.split(',').map(s => s.trim()).filter(Boolean);
    const edges = JSON.parse(document.getElementById('fw-edges').value);
    if (nodes.length === 0) throw new Error('Nodes cannot be empty');

    setLoading(btn, true);
    const data = await apiFetch('/graph/floyd-warshall', { nodes, edges });

    // Build distance matrix table
    const headerCells = nodes.map(n => `<th>${n}</th>`).join('');
    const bodyRows = nodes.map(from => {
      const cells = nodes.map(to => {
        const dist = data.distance_matrix[from]?.[to];
        const cls  = from === to ? 'diag' : dist === null ? 'inf' : '';
        return `<td class="${cls}">${from === to ? '0' : dist === null ? '∞' : dist}</td>`;
      }).join('');
      return `<tr><th>${from}</th>${cells}</tr>`;
    }).join('');

    const html = `
      <div class="result-card success">
        <div class="result-title">🗺️ Floyd-Warshall — All-Pairs Shortest Paths</div>
        <div class="result-meta">
          ${metaBadge('Nodes', nodes.length)}
          ${metaBadge('Edges', edges.length, 'var(--amber)')}
          ${metaBadge('Relaxations', data.steps.length, 'var(--cyan)')}
          ${metaBadge('Time', data.time, 'var(--text-2)')}
        </div>
        <p style="font-size:0.72rem;color:var(--text-2);margin-bottom:10px">Distance Matrix (shortest path costs)</p>
        <div style="overflow-x:auto">
          <table class="matrix-table">
            <thead><tr><th></th>${headerCells}</tr></thead>
            <tbody>${bodyRows}</tbody>
          </table>
        </div>
      </div>`;
    showResult('fw-result', html);
    toast('Floyd-Warshall complete', 'success');
  } catch (e) {
    showResult('fw-result', errorCard(e.message));
    toast(e.message, 'error');
  } finally {
    setLoading(btn, false);
  }
});

/* ── Prim's MST ─────────────────────────────────────────────── */
document.getElementById('run-prim').addEventListener('click', async function () {
  const btn = this;
  try {
    const raw   = JSON.parse(document.getElementById('mst-graph').value);
    const start = document.getElementById('mst-start').value.trim();
    if (!start) throw new Error('Start node is required');

    const graph = {};
    for (const [node, edges] of Object.entries(raw)) {
      graph[node] = edges.map(e => Array.isArray(e) ? e : [e[0], e[1]]);
    }

    setLoading(btn, true);
    const data = await apiFetch('/graph/prim', { graph, start });
    showResult('mst-result', renderMSTResult("🌲 Prim's MST", data));
    toast("Prim's MST complete", 'success');
  } catch (e) {
    showResult('mst-result', errorCard(e.message));
    toast(e.message, 'error');
  } finally {
    setLoading(btn, false);
  }
});

/* ── Kruskal's MST ──────────────────────────────────────────── */
document.getElementById('run-kruskal').addEventListener('click', async function () {
  const btn = this;
  try {
    const raw   = JSON.parse(document.getElementById('mst-graph').value);
    const edges = JSON.parse(document.getElementById('mst-edges-kruskal').value);
    const nodes = Object.keys(raw);

    setLoading(btn, true);
    const data = await apiFetch('/graph/kruskal', { nodes, edges });
    showResult('mst-result', renderMSTResult("🌿 Kruskal's MST", data));
    toast("Kruskal's MST complete", 'success');
  } catch (e) {
    showResult('mst-result', errorCard(e.message));
    toast(e.message, 'error');
  } finally {
    setLoading(btn, false);
  }
});

function renderMSTResult(label, data) {
  const edgeRows = (data.mst_edges || []).map(e => `
    <tr>
      <td>${e.from}</td>
      <td>${e.to}</td>
      <td style="color:var(--cyan)">${e.weight}</td>
    </tr>`).join('');

  return `
    <div class="result-card success">
      <div class="result-title">${label}</div>
      <div class="result-meta">
        ${metaBadge('Total Cost', data.total_cost, 'var(--green)')}
        ${metaBadge('Edges in MST', (data.mst_edges || []).length, 'var(--amber)')}
        ${metaBadge('Time', data.time, 'var(--text-2)')}
      </div>
      <div class="dynamic-table-wrap">
        <table class="dynamic-table">
          <thead><tr><th>From</th><th>To</th><th>Weight</th></tr></thead>
          <tbody>${edgeRows || '<tr><td colspan="3" style="color:var(--text-3);text-align:center">No edges</td></tr>'}</tbody>
        </table>
      </div>
    </div>`;
}
