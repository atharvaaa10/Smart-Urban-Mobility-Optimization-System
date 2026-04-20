# 🏙️ Smart Urban Mobility & Optimization System

A premium, full-stack logistical optimization platform that integrates advanced algorithms from **Graph Theory**, **Dynamic Programming**, **Greedy Heuristics**, and **Backtracking** to solve complex urban mobility challenges.

![System Showcase](https://img.shields.io/badge/Status-Presentation_Ready-emerald?style=for-the-badge)
![Tech Stack](https://img.shields.io/badge/Python-Flask-blue?style=for-the-badge&logo=python)
![UI](https://img.shields.io/badge/UI-Glassmorphism-indigo?style=for-the-badge)

---

## 🚀 Overview

This system is designed as a modular decision-support tool for urban logistics. It doesn't just calculate paths; it simulates a complete city ecosystem where vehicles, requests, and city constraints interact in real-time.

### 🧩 Core Algorithmic Phases
1.  **Divide & Conquer**: High-speed sorting and searching of massive delivery datasets.
2.  **Greedy Algorithms**: Real-time task allocation and fractional knapsack optimization for fleet loading.
3.  **Dynamic Programming**: Optimal route selection (Held-Karp TSP) and delivery chain optimization.
4.  **Graph Algorithms**: Robust routing via Dijkstra and all-pairs analysis via Floyd-Warshall.
5.  **Backtracking & Branch & Bound**: Hard-constraint validation (N-Queens, Graph Coloring, TSP B&B).
6.  **Algorithm Analysis**: Empirical performance benchmarking and complexity visualization.
7.  **City Simulation**: Cross-module integration for real-world scenarios.

---

## 🎨 Premium UI Features

- **Glassmorphism 2.0**: Sophisticated backdrop blur and saturation effects.
- **Micro-Animations**: Shimmering loading states, staggered entrance transitions, and card-lift effects.
- **Responsive Dashboard**: Unified control center with "Live Simulation" logs.
- **Chart.js Integration**: Real-time performance benchmarking charts.

---

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8+
- pip

### 1. Clone & Install
```bash
# Clone the repository
git clone <repository-url>
cd smart-urban-mobility

# Install dependencies
pip install -r requirements.txt
```

### 2. Run the Application
```bash
python app.py
```
*Access the dashboard at `http://127.0.0.1:5000`*

---

## 📂 Project Structure

```text
├── modules/
│   ├── graph/           # Routing & MST
│   ├── greedy/          # Scheduling & Knapsack
│   ├── dynamic_p/       # DP Optimizations
│   ├── backtracking/     # Constraints & B&B
│   ├── analysis/        # Benchmarking Logic
│   └── simulation/      # Orchestration Engine
├── static/
│   ├── css/ style.css   # Glassmorphism Design
│   └── js/  main.js     # Orchestration & UI Logic
├── templates/
│   └── index.html       # Main Dashboard
└── app.py               # Flask Factory
```

---

## 🏆 Presentation Features

- **Pre-loaded Datasets**: Use the `Load Sample` buttons in the dashboard to instantly populate complex scenarios.
- **Robust Error Handling**: Real-time feedback for invalid network topologies or constraints.
- **Computational Transparency**: Step-by-step logs for every algorithm run.

---

*Designed for the Advanced Algorithmic Thinking Phase.*
