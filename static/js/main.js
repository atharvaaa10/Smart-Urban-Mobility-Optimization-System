/* ════════════════════════════════════════════════════════════
   main.js — Navigation, utilities, global helpers
════════════════════════════════════════════════════════════ */

const API = '/api';

/* ── Fetch Utility ──────────────────────────────────────────── */
async function apiFetch(endpoint, body = null, method = 'POST') {
  const opts = {
    method,
    headers: { 'Content-Type': 'application/json' }
  };
  if (body !== null) opts.body = JSON.stringify(body);
  const res = await fetch(`${API}${endpoint}`, opts);
  const data = await res.json();
  if (!res.ok) throw new Error(data.error || `HTTP ${res.status}`);
  return data;
}

/* ── Toast Notifications ────────────────────────────────────── */
function toast(message, type = 'info', duration = 3500) {
  const icons = { success: '✅', error: '❌', info: 'ℹ️' };
  const container = document.getElementById('toastContainer');
  const el = document.createElement('div');
  el.className = `toast ${type}`;
  el.innerHTML = `<span class="toast-icon">${icons[type]}</span><span>${message}</span>`;
  container.appendChild(el);
  setTimeout(() => {
    el.style.animation = 'toastOut 0.3s ease both';
    setTimeout(() => el.remove(), 300);
  }, duration);
}

/* ── Button Loading State ───────────────────────────────────── */
function setLoading(btn, loading) {
  btn.disabled = loading;
  if (loading) {
    btn._originalText = btn.innerHTML;
    btn.innerHTML = '';
    btn.classList.add('loading');
  } else {
    btn.innerHTML = btn._originalText || btn.innerHTML;
    btn.classList.remove('loading');
  }
}

/* ── Show / Hide Result ─────────────────────────────────────── */
function showResult(containerId, html) {
  const el = document.getElementById(containerId);
  el.innerHTML = html;
  el.classList.remove('hidden');
}

function hideResult(containerId) {
  const el = document.getElementById(containerId);
  el.classList.add('hidden');
}

/* ── Parse comma-separated integer array ───────────────────── */
function parseIntArray(str) {
  return str.split(',').map(s => {
    const n = parseInt(s.trim(), 10);
    if (isNaN(n)) throw new Error(`"${s.trim()}" is not a valid integer`);
    return n;
  });
}

/* ── Parse comma-separated float array ─────────────────────── */
function parseFloatArray(str) {
  return str.split(',').map(s => {
    const n = parseFloat(s.trim());
    if (isNaN(n)) throw new Error(`"${s.trim()}" is not a valid number`);
    return n;
  });
}

/* ── Parse n×n matrix from textarea (rows = lines) ─────────── */
function parseMatrix(str) {
  return str.trim().split('\n').map((line, r) => {
    return line.split(',').map((v, c) => {
      const n = parseFloat(v.trim());
      if (isNaN(n)) throw new Error(`Invalid value at row ${r+1}, col ${c+1}`);
      return n;
    });
  });
}

/* ── Build path display HTML ────────────────────────────────── */
function renderPath(nodes) {
  if (!nodes || nodes.length === 0) return '<span style="color:var(--text-3)">No path found</span>';
  return nodes.map((n, i) =>
    `<span class="path-node">${n}</span>${i < nodes.length - 1 ? '<span class="path-arrow">→</span>' : ''}`
  ).join(' ');
}

/* ── Build array cells display ──────────────────────────────── */
function renderArray(arr, highlight = []) {
  return arr.map((v, i) =>
    `<span class="arr-cell ${highlight.includes(i) ? 'highlight' : ''}">${v}</span>`
  ).join('');
}

/* ── Meta badge helper ──────────────────────────────────────── */
function metaBadge(label, value, color = 'var(--cyan)') {
  return `<div class="meta-badge">${label}: <span style="color:${color}">${value}</span></div>`;
}

/* ── Error result card ──────────────────────────────────────── */
function errorCard(message) {
  return `<div class="result-card error">
    <div class="result-title">⚠️ Error</div>
    <p style="color:var(--red);font-size:0.85rem">${message}</p>
  </div>`;
}

/* ── Remove dynamic table row ───────────────────────────────── */
function removeRow(btn) {
  btn.closest('tr').remove();
}

/* ── Section Navigation ─────────────────────────────────────── */
const sidebarEl  = document.getElementById('sidebar');
const mainEl     = document.getElementById('mainContent');
const topBarEl   = document.querySelector('.top-bar');
const topTitle   = document.getElementById('topBarTitle');
const menuToggle = document.getElementById('menuToggle');

let sidebarOpen = window.innerWidth > 900;

function syncSidebar() {
  if (sidebarOpen) {
    sidebarEl.classList.remove('collapsed');
    sidebarEl.classList.add('open');
    mainEl.classList.remove('expanded');
    topBarEl.classList.remove('expanded');
  } else {
    sidebarEl.classList.add('collapsed');
    sidebarEl.classList.remove('open');
    mainEl.classList.add('expanded');
    topBarEl.classList.add('expanded');
  }
}

menuToggle.addEventListener('click', () => {
  sidebarOpen = !sidebarOpen;
  syncSidebar();
});

syncSidebar();

function navigateTo(sectionId) {
  // Update sections
  document.querySelectorAll('.page-section').forEach(s => s.classList.remove('active'));
  const target = document.getElementById(sectionId);
  if (target) target.classList.add('active');

  // Update nav items
  document.querySelectorAll('.nav-item').forEach(a => {
    a.classList.toggle('active', a.dataset.section === sectionId);
  });

  // Update top bar title
  const labels = {
    'dashboard':           'Dashboard',
    'divide-conquer':      'Divide & Conquer',
    'greedy':              'Greedy Algorithms',
    'dynamic-programming': 'Dynamic Programming',
    'graph':               'Graph Algorithms',
    'backtracking':        'Backtracking & Branch & Bound',
    'analysis':            'Algorithm Analysis',
  };
  topTitle.textContent = labels[sectionId] || sectionId;

  // On mobile, close sidebar after navigation
  if (window.innerWidth <= 900) {
    sidebarOpen = false;
    syncSidebar();
  }

  window.scrollTo({ top: 0, behavior: 'smooth' });
}

// Sidebar nav clicks
document.getElementById('sidebarNav').addEventListener('click', e => {
  const item = e.target.closest('.nav-item');
  if (item && item.dataset.section) {
    e.preventDefault();
    navigateTo(item.dataset.section);
  }
});

// Dashboard quick-card clicks
document.querySelectorAll('.quick-card').forEach(card => {
  card.addEventListener('click', () => navigateTo(card.dataset.goto));
});

/* ── Tab Navigation ─────────────────────────────────────────── */
document.querySelectorAll('.tab-bar').forEach(bar => {
  bar.addEventListener('click', e => {
    const btn = e.target.closest('.tab-btn');
    if (!btn) return;

    // Deactivate all buttons in this bar
    bar.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');

    // Find pane container (next sibling panes after the tab-bar)
    const section = bar.closest('.page-section, .tab-pane');
    const tabId = btn.dataset.tab;
    section.querySelectorAll('.tab-pane').forEach(p => {
      p.classList.toggle('active', p.id === tabId);
    });
  });
});

/* ── Ratio update for Greedy Knapsack table ─────────────────── */
document.getElementById('g-items-body').addEventListener('input', () => updateRatios());

function updateRatios() {
  document.querySelectorAll('#g-items-body tr').forEach(row => {
    const inputs = row.querySelectorAll('.tbl-input');
    const ratioCell = row.querySelector('.ratio-cell');
    if (inputs.length >= 2 && ratioCell) {
      const w = parseFloat(inputs[0].value) || 0;
      const v = parseFloat(inputs[1].value) || 0;
      ratioCell.textContent = w > 0 ? (v / w).toFixed(2) : '—';
    }
  });
}

/* ── Add Item / Job buttons ─────────────────────────────────── */
let gItemCounter = 4;
document.getElementById('g-add-item').addEventListener('click', () => {
  const id = String.fromCharCode(64 + gItemCounter++);
  const tbody = document.getElementById('g-items-body');
  const tr = document.createElement('tr');
  tr.innerHTML = `<td>${id}</td>
    <td><input class="tbl-input" type="number" value="10" min="1"/></td>
    <td><input class="tbl-input" type="number" value="50" min="0"/></td>
    <td class="ratio-cell">5.00</td>
    <td><button class="tbl-del" onclick="removeRow(this)">×</button></td>`;
  tbody.appendChild(tr);
});

let dpItemCounter = 4;
document.getElementById('dp-add-item').addEventListener('click', () => {
  const id = String.fromCharCode(64 + dpItemCounter++);
  const tbody = document.getElementById('dp-items-body');
  const tr = document.createElement('tr');
  tr.innerHTML = `<td>${id}</td>
    <td><input class="tbl-input" type="number" value="10" min="1"/></td>
    <td><input class="tbl-input" type="number" value="50" min="0"/></td>
    <td><button class="tbl-del" onclick="removeRow(this)">×</button></td>`;
  tbody.appendChild(tr);
});

let gJobCounter = 5;
document.getElementById('g-add-job').addEventListener('click', () => {
  const id = `J${gJobCounter++}`;
  const tbody = document.getElementById('g-jobs-body');
  const tr = document.createElement('tr');
  tr.innerHTML = `<td>${id}</td>
    <td><input class="tbl-input" type="number" value="2" min="1"/></td>
    <td><input class="tbl-input" type="number" value="15" min="0"/></td>
    <td><button class="tbl-del" onclick="removeRow(this)">×</button></td>`;
  tbody.appendChild(tr);
});

/* ── Load Sample Data ────────────────────────────────────────── */
const SAMPLES = {
  analysis: {
    'an-sort-sizes': '100,500,1000,5000,10000',
    'an-ks-sizes': '10,50,100,250,500',
    'an-tsp-sizes': '4,6,8,10,12'
  },
  simulation: {
    'sim-graph': JSON.stringify({
      nodes: ["Central", "North", "East", "South", "West", "Hub"],
      edges: [
        {from: "Central", to: "North", weight: 2},
        {from: "Central", to: "East", weight: 4},
        {from: "North", to: "West", weight: 3},
        {from: "East", to: "South", weight: 5},
        {from: "West", to: "South", weight: 1},
        {from: "South", to: "Hub", weight: 2},
        {from: "Hub", to: "Central", weight: 6}
      ]
    }, null, 2),
    'sim-vehicles': JSON.stringify([
      {id: "V1", start_node: "Central"},
      {id: "V2", start_node: "South"},
      {id: "V3", start_node: "East"}
    ], null, 2),
    'sim-req-body': [
      ["SR1", "Central", "Hub", "120"],
      ["SR2", "North", "South", "85"],
      ["SR3", "West", "East", "150"],
      ["SR4", "South", "Central", "45"]
    ]
  }
};

function loadSample(sectionId) {
  const data = SAMPLES[sectionId];
  if (!data) return;

  for (const [id, val] of Object.entries(data)) {
    const el = document.getElementById(id);
    if (!el) continue;

    if (id === 'sim-req-body') {
      el.innerHTML = '';
      val.forEach(row => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
          <td>${row[0]}</td>
          <td><input class="tbl-input" style="width:40px" value="${row[1]}"/></td>
          <td><input class="tbl-input" style="width:40px" value="${row[2]}"/></td>
          <td><input class="tbl-input" style="width:40px" value="${row[3]}"/></td>
          <td><button class="tbl-del" onclick="removeRow(this)">×</button></td>
        `;
        el.appendChild(tr);
      });
    } else {
      el.value = val;
    }
  }
  toast(`Loaded sample data for ${sectionId}`, 'success');
}

/* ── Staggered card entry animation ────────────────────────── */
document.querySelectorAll('.stat-card, .quick-card, .glass-card').forEach((card, i) => {
  card.style.animationDelay = `${i * 50}ms`;
  card.style.animation = `fadeSlideIn 0.6s var(--ease) both`;
});
