/* ════════════════════════════════════════════════════════════
   analysis.js — Algorithm comparison charts (Chart.js)
════════════════════════════════════════════════════════════ */

/* ── Chart.js global defaults ───────────────────────────────── */
if (typeof Chart !== 'undefined') {
  Chart.defaults.color = '#94a3b8';
  Chart.defaults.borderColor = 'rgba(255,255,255,0.06)';
  Chart.defaults.font.family = 'Inter, sans-serif';
}

const CHART_COLORS = {
  indigo:  { line: '#6366f1', fill: 'rgba(99,102,241,0.12)' },
  cyan:    { line: '#22d3ee', fill: 'rgba(34,211,238,0.10)' },
  green:   { line: '#10b981', fill: 'rgba(16,185,129,0.10)' },
  amber:   { line: '#f59e0b', fill: 'rgba(245,158,11,0.10)' },
};

let sortChart = null, ksChart = null, tspChart = null;

function makeDataset(label, data, color, dashed = false) {
  return {
    label,
    data,
    borderColor: color.line,
    backgroundColor: color.fill,
    borderWidth: 2,
    borderDash: dashed ? [6, 4] : [],
    pointBackgroundColor: color.line,
    pointRadius: 4,
    pointHoverRadius: 6,
    fill: true,
    tension: 0.4,
  };
}

function chartOptions(xLabel, yLabel) {
  return {
    responsive: true,
    interaction: { mode: 'index', intersect: false },
    plugins: {
      legend: {
        labels: { color: '#94a3b8', padding: 16, usePointStyle: true, pointStyleWidth: 10 }
      },
      tooltip: {
        backgroundColor: 'rgba(10,10,25,0.92)',
        borderColor: 'rgba(255,255,255,0.1)',
        borderWidth: 1,
        padding: 12,
        callbacks: {
          label: ctx => ` ${ctx.dataset.label}: ${Number(ctx.parsed.y).toExponential(3)} s`
        }
      }
    },
    scales: {
      x: {
        title: { display: true, text: xLabel, color: '#64748b', font: { size: 11 } },
        grid: { color: 'rgba(255,255,255,0.04)' },
        ticks: { color: '#64748b' }
      },
      y: {
        title: { display: true, text: yLabel, color: '#64748b', font: { size: 11 } },
        grid: { color: 'rgba(255,255,255,0.06)' },
        ticks: { color: '#64748b', callback: v => v.toExponential(1) }
      }
    }
  };
}

function renderChart(canvasId, chartRef, labels, datasets, xLabel, yLabel) {
  const ctx = document.getElementById(canvasId).getContext('2d');
  if (chartRef) chartRef.destroy();
  return new Chart(ctx, {
    type: 'line',
    data: { labels, datasets },
    options: chartOptions(xLabel, yLabel),
  });
}

/* ── Sorting Comparison ─────────────────────────────────────── */
document.getElementById('run-sort-analysis').addEventListener('click', async function () {
  const btn = this;
  try {
    const sizesRaw = document.getElementById('an-sort-sizes').value;
    const sizes    = parseIntArray(sizesRaw);
    const order    = document.getElementById('an-sort-order').value;
    if (sizes.some(s => s <= 0)) throw new Error('All sizes must be positive');

    setLoading(btn, true);
    toast('Running sorting benchmark…', 'info');
    const data = await apiFetch('/analysis/sorting', { sizes, order });

    sortChart = renderChart(
      'sort-chart', sortChart,
      data.input_sizes,
      [
        makeDataset('Merge Sort', data.times.merge_sort, CHART_COLORS.indigo),
        makeDataset('Quick Sort', data.times.quick_sort, CHART_COLORS.cyan, true),
      ],
      'Input Size (n)', 'Execution Time (s)'
    );

    const cmps = data.comparisons;
    showResult('an-sort-result', `
      <div class="result-card success">
        <div class="result-title">📊 Sorting Benchmark — ${order} order</div>
        <div class="result-meta">
          ${metaBadge('Sizes Tested', data.input_sizes.length)}
          ${metaBadge('Wall Clock', data.wall_clock, 'var(--green)')}
        </div>
        <div class="dynamic-table-wrap">
          <table class="dynamic-table">
            <thead><tr><th>Size</th><th>Merge Time (s)</th><th>Quick Time (s)</th><th>Merge Cmps</th><th>Quick Cmps</th><th>Faster</th></tr></thead>
            <tbody>
              ${data.input_sizes.map((sz, i) => `
                <tr>
                  <td>${sz}</td>
                  <td style="color:var(--accent)">${data.times.merge_sort[i].toExponential(3)}</td>
                  <td style="color:var(--cyan)">${data.times.quick_sort[i].toExponential(3)}</td>
                  <td>${cmps.merge_sort[i].toLocaleString()}</td>
                  <td>${cmps.quick_sort[i].toLocaleString()}</td>
                  <td style="color:var(--green)">${data.times.merge_sort[i] <= data.times.quick_sort[i] ? 'Merge' : 'Quick'}</td>
                </tr>`).join('')}
            </tbody>
          </table>
        </div>
        ${renderComplexityMini(data.complexity)}
      </div>`);

    toast('Sorting benchmark complete!', 'success');
  } catch (e) {
    toast(e.message, 'error');
    showResult('an-sort-result', errorCard(e.message));
  } finally {
    setLoading(btn, false);
  }
});

/* ── Knapsack Comparison ────────────────────────────────────── */
document.getElementById('run-ks-analysis').addEventListener('click', async function () {
  const btn = this;
  try {
    const sizes    = parseIntArray(document.getElementById('an-ks-sizes').value);
    const capacity = parseInt(document.getElementById('an-ks-capacity').value, 10);
    if (isNaN(capacity) || capacity < 1) throw new Error('Capacity must be a positive integer');

    setLoading(btn, true);
    toast('Running knapsack benchmark…', 'info');
    const data = await apiFetch('/analysis/knapsack', { sizes, capacity });

    ksChart = renderChart(
      'ks-chart', ksChart,
      data.input_sizes,
      [
        makeDataset('Greedy Fractional', data.times.greedy_fractional, CHART_COLORS.amber),
        makeDataset('DP 0/1',           data.times.dp_01,             CHART_COLORS.indigo, true),
      ],
      'Number of Items (n)', 'Execution Time (s)'
    );

    showResult('an-ks-result', `
      <div class="result-card success">
        <div class="result-title">📊 Knapsack Benchmark (capacity=${capacity})</div>
        <div class="result-meta">
          ${metaBadge('Sizes Tested', data.input_sizes.length)}
          ${metaBadge('Wall Clock', data.wall_clock, 'var(--green)')}
        </div>
        <div class="dynamic-table-wrap">
          <table class="dynamic-table">
            <thead><tr><th>Items</th><th>Greedy Time (s)</th><th>DP 0/1 Time (s)</th><th>Greedy Value</th><th>DP Value</th></tr></thead>
            <tbody>
              ${data.input_sizes.map((sz, i) => `
                <tr>
                  <td>${sz}</td>
                  <td style="color:var(--amber)">${data.times.greedy_fractional[i].toExponential(3)}</td>
                  <td style="color:var(--accent)">${data.times.dp_01[i].toExponential(3)}</td>
                  <td>${data.values.greedy_fractional[i]}</td>
                  <td>${data.values.dp_01[i]}</td>
                </tr>`).join('')}
            </tbody>
          </table>
        </div>
        ${renderComplexityMini(data.complexity)}
      </div>`);

    toast('Knapsack benchmark complete!', 'success');
  } catch (e) {
    toast(e.message, 'error');
    showResult('an-ks-result', errorCard(e.message));
  } finally {
    setLoading(btn, false);
  }
});

/* ── TSP Comparison ─────────────────────────────────────────── */
document.getElementById('run-tsp-analysis').addEventListener('click', async function () {
  const btn = this;
  try {
    const sizes = parseIntArray(document.getElementById('an-tsp-sizes').value);

    setLoading(btn, true);
    toast('Running TSP benchmark (this may take a moment)…', 'info', 5000);
    const data = await apiFetch('/analysis/tsp', { sizes });

    tspChart = renderChart(
      'tsp-chart', tspChart,
      data.input_sizes,
      [
        makeDataset('Held-Karp DP', data.times.tsp_dp,  CHART_COLORS.green),
        makeDataset('Branch & Bound', data.times.tsp_bnb, CHART_COLORS.indigo, true),
      ],
      'Number of Cities (n)', 'Execution Time (s)'
    );

    showResult('an-tsp-result', `
      <div class="result-card success">
        <div class="result-title">📊 TSP Benchmark</div>
        <div class="result-meta">
          ${metaBadge('Sizes Tested', data.input_sizes.length)}
          ${metaBadge('Wall Clock', data.wall_clock, 'var(--green)')}
          ${data.warning ? metaBadge('⚠️ Warning', data.warning, 'var(--amber)') : ''}
        </div>
        <div class="dynamic-table-wrap">
          <table class="dynamic-table">
            <thead><tr><th>Cities</th><th>DP Time (s)</th><th>B&B Time (s)</th><th>DP Cost</th><th>B&B Cost</th></tr></thead>
            <tbody>
              ${data.input_sizes.map((sz, i) => `
                <tr>
                  <td>${sz}</td>
                  <td style="color:var(--green)">${data.times.tsp_dp[i].toExponential(3)}</td>
                  <td style="color:var(--accent)">${data.times.tsp_bnb[i].toExponential(3)}</td>
                  <td>${data.costs.tsp_dp[i] ?? '—'}</td>
                  <td>${data.costs.tsp_bnb[i] ?? '—'}</td>
                </tr>`).join('')}
            </tbody>
          </table>
        </div>
        ${renderComplexityMini(data.complexity)}
      </div>`);

    toast('TSP benchmark complete!', 'success');
  } catch (e) {
    toast(e.message, 'error');
    showResult('an-tsp-result', errorCard(e.message));
  } finally {
    setLoading(btn, false);
  }
});

/* ── Complexity Table ───────────────────────────────────────── */
document.getElementById('run-complexity-table').addEventListener('click', async function () {
  const btn = this;
  try {
    setLoading(btn, true);
    const data = await apiFetch('/analysis/complexity', null, 'GET');

    const rows = Object.entries(data.algorithms).map(([key, info]) => `
      <tr>
        <td style="color:var(--text);font-weight:500">${info.name}</td>
        <td><span class="meta-badge" style="font-size:0.7rem">${info.module}</span></td>
        <td style="color:var(--green);font-family:'JetBrains Mono',monospace;font-size:0.76rem">${info.time_best}</td>
        <td style="color:var(--amber);font-family:'JetBrains Mono',monospace;font-size:0.76rem">${info.time_avg}</td>
        <td style="color:var(--red);font-family:'JetBrains Mono',monospace;font-size:0.76rem">${info.time_worst}</td>
        <td style="color:var(--cyan);font-family:'JetBrains Mono',monospace;font-size:0.76rem">${info.space}</td>
      </tr>`).join('');

    showResult('complexity-table-result', `
      <div class="result-card success">
        <div class="result-title">📚 Algorithm Complexity Registry (${data.count} algorithms)</div>
        <div class="dynamic-table-wrap" style="max-height:600px;overflow-y:auto">
          <table class="dynamic-table">
            <thead>
              <tr>
                <th>Algorithm</th><th>Module</th>
                <th style="color:var(--green)">Best</th>
                <th style="color:var(--amber)">Average</th>
                <th style="color:var(--red)">Worst</th>
                <th style="color:var(--cyan)">Space</th>
              </tr>
            </thead>
            <tbody>${rows}</tbody>
          </table>
        </div>
      </div>`);
    toast('Complexity data loaded!', 'success');
  } catch (e) {
    showResult('complexity-table-result', errorCard(e.message));
    toast(e.message, 'error');
  } finally {
    setLoading(btn, false);
  }
});

/* ── Complexity mini summary ─────────────────────────────────── */
function renderComplexityMini(complexity) {
  if (!complexity) return '';
  const rows = Object.entries(complexity).map(([key, info]) => `
    <tr>
      <td style="color:var(--text)">${info.name}</td>
      <td style="color:var(--amber);font-family:'JetBrains Mono',monospace;font-size:0.74rem">${info.time_avg}</td>
      <td style="color:var(--cyan);font-family:'JetBrains Mono',monospace;font-size:0.74rem">${info.space}</td>
    </tr>`).join('');
  return `
    <p style="font-size:0.72rem;color:var(--text-2);margin:14px 0 8px">Complexity Reference</p>
    <div class="dynamic-table-wrap">
      <table class="dynamic-table">
        <thead><tr><th>Algorithm</th><th>Time (avg)</th><th>Space</th></tr></thead>
        <tbody>${rows}</tbody>
      </table>
    </div>`;
}
