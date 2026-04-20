/* ════════════════════════════════════════════════════════════
   divide_conquer.js — Sorting & Searching
════════════════════════════════════════════════════════════ */

/* ── Shared result renderer ─────────────────────────────────── */
function renderSortResult(containerId, label, data) {
  const cells = renderArray(data.result);
  const html = `
    <div class="result-card success">
      <div class="result-title">${label} — Result</div>
      <div class="result-meta">
        ${metaBadge('Comparisons', data.comparisons, 'var(--amber)')}
        ${metaBadge('Time', data.time, 'var(--green)')}
        ${metaBadge('Elements', data.result.length)}
      </div>
      <p style="font-size:0.75rem;color:var(--text-2);margin-bottom:8px">Sorted Array</p>
      <div class="array-display">${cells}</div>
    </div>`;
  showResult(containerId, html);
}

/* ── Merge Sort ─────────────────────────────────────────────── */
document.getElementById('run-merge-sort').addEventListener('click', async function () {
  const btn = this;
  try {
    const arr = parseIntArray(document.getElementById('sort-array').value);
    setLoading(btn, true);
    const data = await apiFetch('/divide-conquer/merge-sort', { array: arr });
    renderSortResult('sort-result', '🔀 Merge Sort', data);
    toast('Merge Sort complete', 'success');
  } catch (e) {
    showResult('sort-result', errorCard(e.message));
    toast(e.message, 'error');
  } finally {
    setLoading(btn, false);
  }
});

/* ── Quick Sort ─────────────────────────────────────────────── */
document.getElementById('run-quick-sort').addEventListener('click', async function () {
  const btn = this;
  try {
    const arr = parseIntArray(document.getElementById('sort-array').value);
    setLoading(btn, true);
    const data = await apiFetch('/divide-conquer/quick-sort', { array: arr });
    renderSortResult('sort-result', '⚡ Quick Sort', data);
    toast('Quick Sort complete', 'success');
  } catch (e) {
    showResult('sort-result', errorCard(e.message));
    toast(e.message, 'error');
  } finally {
    setLoading(btn, false);
  }
});

/* ── Compare Both (run sequentially, render side-by-side) ───── */
document.getElementById('run-both-sort').addEventListener('click', async function () {
  const btn = this;
  try {
    const arr = parseIntArray(document.getElementById('sort-array').value);
    setLoading(btn, true);
    const [m, q] = await Promise.all([
      apiFetch('/divide-conquer/merge-sort', { array: arr }),
      apiFetch('/divide-conquer/quick-sort', { array: arr }),
    ]);

    const html = `
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">
        <div class="result-card success">
          <div class="result-title">🔀 Merge Sort</div>
          <div class="result-meta">
            ${metaBadge('Comparisons', m.comparisons, 'var(--amber)')}
            ${metaBadge('Time', m.time, 'var(--green)')}
          </div>
          <div class="array-display">${renderArray(m.result)}</div>
        </div>
        <div class="result-card success">
          <div class="result-title">⚡ Quick Sort</div>
          <div class="result-meta">
            ${metaBadge('Comparisons', q.comparisons, 'var(--amber)')}
            ${metaBadge('Time', q.time, 'var(--green)')}
          </div>
          <div class="array-display">${renderArray(q.result)}</div>
        </div>
      </div>
      <div class="result-card" style="margin-top:12px">
        <div class="result-title">📊 Comparison</div>
        <div class="result-meta">
          ${metaBadge('Merge Comparisons', m.comparisons, 'var(--accent)')}
          ${metaBadge('Quick Comparisons', q.comparisons, 'var(--cyan)')}
          ${m.comparisons <= q.comparisons
            ? metaBadge('Winner', 'Merge Sort (fewer comparisons)', 'var(--green)')
            : metaBadge('Winner', 'Quick Sort (fewer comparisons)', 'var(--green)')}
        </div>
      </div>`;
    showResult('sort-result', html);
    toast('Comparison complete', 'success');
  } catch (e) {
    showResult('sort-result', errorCard(e.message));
    toast(e.message, 'error');
  } finally {
    setLoading(btn, false);
  }
});

/* ── Binary Search ──────────────────────────────────────────── */
document.getElementById('run-binary-search').addEventListener('click', async function () {
  const btn = this;
  try {
    const arr    = parseIntArray(document.getElementById('search-array').value);
    const target = parseInt(document.getElementById('search-target').value, 10);
    if (isNaN(target)) throw new Error('Target must be an integer');
    setLoading(btn, true);
    const data = await apiFetch('/divide-conquer/binary-search', { array: arr, target });
    renderSearchResult('search-result', '🔍 Binary Search', data, arr, target);
    toast('Binary Search complete', 'success');
  } catch (e) {
    showResult('search-result', errorCard(e.message));
    toast(e.message, 'error');
  } finally {
    setLoading(btn, false);
  }
});

/* ── Linear Search (client-side — no API endpoint exists) ───── */
document.getElementById('run-linear-search').addEventListener('click', function () {
  try {
    const arr    = parseIntArray(document.getElementById('search-array').value);
    const target = parseInt(document.getElementById('search-target').value, 10);
    if (isNaN(target)) throw new Error('Target must be an integer');

    const t0 = performance.now();
    let foundIdx = -1;
    let comparisons = 0;
    for (let i = 0; i < arr.length; i++) {
      comparisons++;
      if (arr[i] === target) { foundIdx = i; break; }
    }
    const elapsed = ((performance.now() - t0) / 1000).toFixed(8);

    const result = {
      result: foundIdx,
      comparisons,
      time: `${elapsed} seconds`,
      steps: []
    };
    renderSearchResult('search-result', '🔎 Linear Search', result, arr, target);
    toast('Linear Search complete', 'success');
  } catch (e) {
    showResult('search-result', errorCard(e.message));
    toast(e.message, 'error');
  }
});

function renderSearchResult(containerId, label, data, arr, target) {
  const found  = data.result !== -1 && data.result !== null;
  const idx    = data.result;
  const highlights = found ? [idx] : [];

  const html = `
    <div class="result-card ${found ? 'success' : 'error'}">
      <div class="result-title">${label}</div>
      <div class="result-meta">
        ${found
          ? metaBadge('Found at index', idx, 'var(--green)')
          : '<div class="meta-badge"><span style="color:var(--red)">Not found</span></div>'}
        ${metaBadge('Comparisons', data.comparisons, 'var(--amber)')}
        ${metaBadge('Target', target, 'var(--cyan)')}
        ${metaBadge('Time', data.time, 'var(--text-2)')}
      </div>
      <div class="array-display">${renderArray(arr, highlights)}</div>
    </div>`;
  showResult(containerId, html);
}
