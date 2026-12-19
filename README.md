# 👻 Labyrinthe Hanté

A Python maze-solving project implementing graph search and pathfinding algorithms, with a visual game built using Pygame.

## 🎯 Project Overview

The goal is to explore and solve mazes using different search algorithms while considering different terrain movement costs.

The project compares the performance, exploration efficiency, and path costs of several algorithms.

## 🧠 Implemented Algorithms

- **BFS (Breadth-First Search):** Finds a path with the fewest steps.
- **Dijkstra:** Finds the minimum-cost path.
- **A\* (A-Star):** Uses the Manhattan heuristic to guide the search.
- **Weighted A\*:** Allows a trade-off between path optimality and exploration efficiency.

## 🛠️ Technologies

- Python 3.8+
- Pygame
- `heapq` and `collections.deque`

## 🚀 Installation

Install the required dependency:

```bash
python -m pip install pygame
```

## ▶️ Run the Project

Start the game with the default map:

```bash
python jeu.py
```

Run the game with the second map:

```bash
python jeu.py cartes/marais.txt
```

## 🧪 Tests and Benchmark

Run the automated tests:

```bash
python tests_algos.py
```

Run the performance benchmark:

```bash
python course.py
```

The benchmark compares the algorithms on different maps and maze sizes.

## 🎮 Game Controls

| Key | Action |
|---|---|
| Arrow keys / ZQSD | Move |
| E | Toggle exploration visualization |
| C | Compare algorithms |
| H | Change A* weight |
| P | Pause |
| R | Restart |
| Esc | Quit |

## 📁 Project Structure

```text
Labyrinthe-hante/
├── algos.py
├── carte.py
├── jeu.py
├── course.py
├── tests_algos.py
├── LISEZMOI.txt
└── cartes/
    ├── manoir.txt
    └── marais.txt
```

## 📌 Learning Objectives

- Represent a maze as a graph.
- Understand graph traversal and shortest-path algorithms.
- Work with weighted graphs and heuristics.
- Compare algorithm performance experimentally.

---

**Academic project — Pathfinding and Artificial Intelligence.**
