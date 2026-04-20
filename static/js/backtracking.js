/* ════════════════════════════════════════════════════════════
   backtracking.js — N-Queens, Graph Coloring, TSP B&B
════════════════════════════════════════════════════════════ */

/* ── N-Queens ───────────────────────────────────────────────── */
let queensSolutions = [];
let queensCurrent   = 0;

document.getElementById('run-queens').addEventListener('click', async function () {
  const btn = this;
  try {
    const n = parseInt(document.getElementById('queens-n').value, 10);
    if (isNaN(n) || n < 1 || n > 12) throw new Error('N must be between 1 and 12');

    setLoading(btn, true);
    const data = await apiFetch('/backtracking/n-queens', { n });

    queensSolutions = data.boards;
    queensCurrent   = 0;

    if (queensSolutions.length === 0) {
      showResult('queens-result', `<div class="result-card error">
        <div class="result-title">No solutions found for N=${n}</div>
      </div>`);
      document.getElementById('queens-board-wrap').classList.add('hidden');
    } else {
      document.getElementById('queens-board-wrap').classList.remove('hidden');
      renderQueensBoard(n);
      updateQueensCounter(data.solution_count);
    }

    showResult('queens-result', `
      <div class="result-card success">
        <div class="result-title">♛ N-Queens (N=${n})</div>
        <div class="result-meta">
          ${metaBadge('Solutions Found', data.solution_count, 'var(--green)')}
          ${metaBadge('Nodes Explored', data.nodes_explored, 'var(--amber)')}
          ${metaBadge('Time', data.time, 'var(--text-2)')}
        </div>
        <p style="font-size:0.72rem;color:var(--text-3)">
          Use the arrows on the board to navigate between solutions.
        </p>
      </div>`);
    toast(`Found ${data.solution_count} solution(s)!`, 'success');
  } catch (e) {
    showResult('queens-result', errorCard(e.message));
    document.getElementById('queens-board-wrap').classList.add('hidden');
    toast(e.message, 'error');
  } finally {
    setLoading(btn, false);
  }
});

function renderQueensBoard(n) {
  const board = queensSolutions[queensCurrent];
  const size  = Math.min(40, Math.floor(320 / (n || 1)));
  const boardEl = document.getElementById('queens-board');
  boardEl.style.gridTemplateColumns = `repeat(${n}, ${size}px)`;

  boardEl.innerHTML = board.flatMap((row, r) =>
    row.split('').map((cell, c) => {
      const isLight = (r + c) % 2 === 0;
      const isQueen = cell === 'Q';
      return `<div class="nq-cell ${isQueen ? 'queen' : (isLight ? 'light' : 'dark')}"
                   style="width:${size}px;height:${size}px;font-size:${size * 0.6}px">
                ${isQueen ? '♛' : ''}
              </div>`;
    })
  ).join('');
}

function updateQueensCounter(total) {
  document.getElementById('queens-counter').textContent =
    `${queensCurrent + 1} / ${total}`;
}

document.getElementById('queens-prev').addEventListener('click', () => {
  if (queensSolutions.length === 0) return;
  queensCurrent = (queensCurrent - 1 + queensSolutions.length) % queensSolutions.length;
  const n = queensSolutions[0].length;
  renderQueensBoard(n);
  updateQueensCounter(queensSolutions.length);
});

document.getElementById('queens-next').addEventListener('click', () => {
  if (queensSolutions.length === 0) return;
  queensCurrent = (queensCurrent + 1) % queensSolutions.length;
  const n = queensSolutions[0].length;
  renderQueensBoard(n);
  updateQueensCounter(queensSolutions.length);
});

/* ── Graph Coloring ─────────────────────────────────────────── */
const COLOR_PALETTE = [
  '#6366f1', '#22d3ee', '#10b981', '#f59e0b',
  '#ef4444', '#a78bfa', '#34d399', '#fb923c',
  '#f472b6', '#60a5fa', '#4ade80', '#fbbf24'
];

document.getElementById('run-coloring').addEventListener('click', async function () {
  const btn = this;
  try {
    const graph = JSON.parse(document.getElementById('color-graph').value);
    const kVal  = document.getElementById('color-k').value.trim();
    const body  = { graph };
    if (kVal !== '') {
      const k = parseInt(kVal, 10);
      if (isNaN(k) || k < 1) throw new Error('Number of colors must be a positive integer');
      body.num_colors = k;
    }

    setLoading(btn, true);
    const data = await apiFetch('/backtracking/graph-coloring', body);

    let html;
    if (!data.is_solvable) {
      html = `<div class="result-card error">
        <div class="result-title">Graph Coloring — Not Solvable</div>
        <div class="result-meta">
          ${metaBadge('Colors Tried', body.num_colors || '?', 'var(--red)')}
          ${metaBadge('Time', data.time, 'var(--text-2)')}
        </div>
        <p style="color:var(--red);font-size:0.85rem">The graph cannot be colored with ${body.num_colors || 'given'} color(s).</p>
      </div>`;
    } else {
      const coloring = data.coloring;
      const swatches = Object.entries(coloring).map(([node, color]) => {
        const hex = COLOR_PALETTE[(color - 1) % COLOR_PALETTE.length];
        return `<div class="color-swatch" style="background:${hex}22;border-color:${hex}55;color:${hex}">
          ${node} → Color ${color}
        </div>`;
      }).join('');

      // Check for chromatic number result
      const chromStr = data.chromatic_number !== undefined
        ? metaBadge('Chromatic Number', data.chromatic_number, 'var(--green)')
        : metaBadge('Colors Used', Math.max(...Object.values(coloring)), 'var(--cyan)');

      html = `
        <div class="result-card success">
          <div class="result-title">🎨 Graph Coloring — Solution</div>
          <div class="result-meta">
            ${chromStr}
            ${metaBadge('Nodes', Object.keys(coloring).length)}
            ${metaBadge('Nodes Explored', data.nodes_explored, 'var(--amber)')}
            ${metaBadge('Time', data.time, 'var(--text-2)')}
          </div>
          <p style="font-size:0.72rem;color:var(--text-2);margin-bottom:10px">Node → Color Assignment</p>
          <div style="display:flex;flex-wrap:wrap;gap:8px">${swatches}</div>
        </div>`;
    }
    showResult('color-result', html);
    toast(data.is_solvable ? 'Graph colored successfully!' : 'Not solvable with given colors', data.is_solvable ? 'success' : 'error');
  } catch (e) {
    showResult('color-result', errorCard(e.message));
    toast(e.message, 'error');
  } finally {
    setLoading(btn, false);
  }
});

/* ── TSP Branch & Bound ─────────────────────────────────────── */
document.getElementById('run-bt-tsp').addEventListener('click', async function () {
  const btn = this;
  try {
    const mat = parseMatrix(document.getElementById('bt-tsp-matrix').value);
    const n   = mat.length;
    if (n < 2)  throw new Error('Need at least 2 cities');
    if (n > 12) throw new Error('TSP B&B is limited to 12 cities');
    mat.forEach((row, i) => {
      if (row.length !== n) throw new Error(`Row ${i+1} has ${row.length} values, expected ${n}`);
    });

    setLoading(btn, true);
    const data = await apiFetch('/backtracking/tsp-bnb', { distance_matrix: mat });

    const path = data.optimal_path || [];
    const pathHtml = renderPath(path.map(i => `City ${i}`));

    const html = `
      <div class="result-card success">
        <div class="result-title">🚀 TSP — Branch &amp; Bound Solution</div>
        <div class="result-meta">
          ${metaBadge('Min Cost', data.min_cost ?? '∞', 'var(--green)')}
          ${metaBadge('Cities', n, 'var(--cyan)')}
          ${metaBadge('B&B Nodes', data.nodes_explored, 'var(--amber)')}
          ${metaBadge('Time', data.time, 'var(--text-2)')}
        </div>
        <p style="font-size:0.72rem;color:var(--text-2);margin-bottom:8px">Optimal Tour</p>
        <div class="path-display">${path.length ? pathHtml : '<span style="color:var(--red)">No valid tour found</span>'}</div>
        <p style="font-size:0.68rem;color:var(--text-3);margin-top:10px">
          Branch &amp; Bound prunes subtrees whose lower bound ≥ current best cost.
        </p>
      </div>`;
    showResult('bt-tsp-result', html);
    toast(`Optimal tour cost: ${data.min_cost}`, 'success');
  } catch (e) {
    showResult('bt-tsp-result', errorCard(e.message));
    toast(e.message, 'error');
  } finally {
    setLoading(btn, false);
  }
});
