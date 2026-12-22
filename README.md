# NETWALK – Human vs Computer (NetPuzzle)

A modular Python and Tkinter implementation of the **NetWalk** puzzle game featuring **Human vs Computer** gameplay, developed for **23CSE211 – Design and Analysis of Algorithms (DAA)**.

---

## Overview

**NetPuzzle (NETWALK)** models an $N \times N$ grid of rotatable network tiles as an undirected graph. Starting from a central power source, players take turns rotating tiles clockwise by 90 degrees to establish matching connections until every tile in the network is powered.

---

## Problem Statement

Given an $N \times N$ grid of network tiles with a fixed power source at the center `(N // 2, N // 2)`, the tiles are initially scrambled by random 90° clockwise rotations. Two players—a **Human** and a **Computer** opponent—alternate turns rotating one non-power tile per turn. The objective is to restore valid bidirectional connections across the grid so that power propagates from the center to all $N^2$ tiles.

---

## Project Objectives

- Represent a 2D puzzle grid as an undirected graph where tiles are vertices and directional ports (`N`, `E`, `S`, `W`) form edges.
- Generate guaranteed-solvable, randomized NetWalk puzzles using **Depth First Search (DFS)** spanning-tree construction.
- Compute real-time power propagation from the central source using **Breadth First Search (BFS)**.
- Implement a **Greedy** computer opponent driven by **sorting-based tile degree prioritization**.
- Separate backend algorithms, board rendering, UI screens, and unit tests into a clean, modular architecture.

---

## Technologies Used

- **Language:** Python 3
- **GUI Framework:** Tkinter (`tkinter`, `tkinter.messagebox`)
- **Testing:** Python Standard Library `unittest`
- **Standard Library Modules:** `random`, `collections.deque`, `copy`

---

## Algorithms Implemented

| Component | Algorithm / Technique | Purpose | Time Complexity |
| :--- | :--- | :--- | :--- |
| Puzzle Generation | **Depth First Search (DFS)** | Builds a random spanning tree from the center tile | $O(N^2)$ |
| Puzzle Scrambling | **Randomized Rotation** | Rotates each non-power tile $0$–$3$ times | $O(N^2)$ |
| Power Propagation | **Breadth First Search (BFS)** | Traverses active connections from `(N//2, N//2)` | $O(N^2)$ |
| Computer Move | **Greedy + Sorting** | Sorts tiles by degree (descending) and rotates first mismatch | $O(N^2 \log N)$ |

---

## Algorithm Explanations

### 1. Graph Representation (`core/graph.py`)
Each cell `(i, j)` in the $N \times N$ grid is represented by a `PuzzleTile` vertex containing a `connections` set of open directions (`'N'`, `'E'`, `'S'`, `'W'`). An undirected edge exists between two adjacent tiles if and only if one tile connects in direction `d` and its neighbor in direction `d` connects in `OPPOSITE[d]`.

### 2. Depth First Search (DFS) – Puzzle Generation (`core/algorithms.py`)
In `generate_solution_dfs()`, puzzle creation starts at the center power tile `(n // 2, n // 2)` and uses an explicit stack to perform a randomized iterative DFS:
- At each step, unvisited grid neighbors are collected.
- If unvisited neighbors exist, one is chosen at random (`random.choice`), bidirectional connections are added between the current tile and the neighbor, and the neighbor is pushed onto the stack.
- If no unvisited neighbors remain, the algorithm backtracks by popping the stack.

Because DFS visits every cell exactly once without cycles, it produces a valid spanning tree where every tile is reachable from the power source.

### 3. Breadth First Search (BFS) – Power Propagation (`core/algorithms.py`)
In `compute_active_bfs()`, power flow is recomputed after every rotation:
- A `deque` is initialized with the center power source `(n // 2, n // 2)`, marked active in `active`.
- For each popped tile `(i, j)`, each outgoing direction `d` in `tile.connections` is checked against the neighbor `(ni, nj)`.
- If `(ni, nj)` is within bounds, has `OPPOSITE[d]` in its connections, and is not yet active, it is marked active and enqueued.

### 4. Greedy Approach & Sorting – Computer Moves (`core/algorithms.py`)
In `greedy_computer_move()`, the computer selects its move greedily:
1. Every tile `(i, j)` is paired with its target degree `len(solution_state[i][j])`.
2. The list is sorted in descending order of degree (`tiles.sort(reverse=True)`), prioritizing hub/junction tiles (degree 3 or 4) before straight/corner tiles (degree 2) and leaf nodes (degree 1).
3. The computer scans the sorted list and rotates the first non-power tile whose current connections differ from `solution_state[i][j]`, then `NetPuzzle` recomputes active power with BFS.

---

## Repository Structure

```text
netpuzzle/
├── core/
│   ├── __init__.py
│   ├── puzzle.py              # NetPuzzle game engine & state management
│   ├── graph.py               # Direction constants, rotate_set, PuzzleTile vertex
│   └── algorithms.py          # DFS generator, tile shuffler, BFS power, Greedy AI
├── netwalk_board_component/
│   ├── __init__.py
│   └── board.py               # NetwalkBoard Tkinter canvas & click mapping
├── ui/
│   ├── __init__.py
│   ├── menu.py                # MainMenu screen, grid size parser & rules dialog
│   ├── game_screen.py         # GameScreen turn controller & status display
│   └── components.py          # Theme constants & styled Tkinter button helpers
├── tests/
│   ├── __init__.py
│   ├── test_dfs.py            # DFS spanning-tree & connectivity tests
│   ├── test_bfs.py            # BFS power propagation tests
│   ├── test_greedy.py         # Greedy degree-prioritization & solver tests
│   └── test_game.py           # Tile rotation, invariants & UI helper tests
├── DAA_R1.py                  # Original single-file reference implementation
├── app.py                     # Main modular application entry point
├── LICENSE
├── README.md
├── requirements.txt
└── .gitignore
```

---

## System Architecture & Execution Flow

1. `app.py` (`NetGameUI`) initializes the Tkinter root window and opens `MainMenu`.
2. The user enters a grid size $N$ (clamped to `3`–`15`, default `7`) and clicks **PLAY GAME**.
3. `GameScreen` creates `NetPuzzle(size)`, which generates a solved spanning tree via DFS, saves `solution_state`, scrambles tiles randomly, and runs BFS to mark initially powered tiles.
4. `NetwalkBoard` renders the grid, wires, center power node, and endpoints onto the Tkinter canvas.
5. On the **Human** turn, clicking any non-power tile rotates it 90° clockwise and updates BFS power propagation.
6. If the puzzle is not yet solved, the **Computer** executes `computer_move()` after 500 ms.
7. Turns alternate until `is_solved()` returns `True`, displaying the winner (`HUMAN` or `COMPUTER`).

---

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/navadeepkollipara1951-commits/netpuzzle.git
   cd netpuzzle
   ```

2. **Verify Python 3 and Tkinter:**
   No external packages are required (`requirements.txt` documents standard library usage). Ensure Python 3 is installed with Tkinter support:
   ```bash
   python3 --version
   python3 -m tkinter
   ```
   *(On Debian/Ubuntu Linux, if Tkinter is missing, install it with `sudo apt-get install python3-tk`.)*

---

## How to Run

Run the modular application from the repository root:

```bash
python3 app.py
```

*(The original single-file reference implementation is preserved in `DAA_R1.py`.)*

---

## Running Tests

Run the full `unittest` suite from the repository root:

```bash
python3 -m unittest discover -s tests -v
```

---

## Game Rules & Features

- **Grid Size:** Configurable $N \times N$ board (minimum `3`, maximum `15`, default `7`).
- **Power Source:** Located at the center tile `(N // 2, N // 2)` (red node); cannot be rotated.
- **Controls:** Left-click any non-power tile to rotate its connections 90° clockwise.
- **Visual Feedback:** Powered wires and endpoints light up in cyan (`#38bdf8`); unpowered connections remain dark slate/blue.
- **Turn-Based Play:** Human plays first, followed automatically by the Greedy Computer opponent.
- **Win Condition:** The first player whose move powers all tiles on the board wins.
- **Menu Controls:** Includes **PLAY GAME**, **RULES** popup, **NEW GAME** reset, and **← MAIN MENU** navigation.

---

## Team & Course Information

- **Course:** `23CSE211` – Design and Analysis of Algorithms
- **Group:** Group No: `05`
- **License:** MIT License – Copyright (c) 2026 Kollipara Nvsp Navadeep (see [LICENSE](LICENSE))
