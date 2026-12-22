"""NetPuzzle game engine managing grid state, turns, and win conditions."""

import copy

from core.algorithms import (
    compute_active_bfs,
    generate_solution_dfs,
    greedy_computer_move,
    shuffle_tiles,
)
from core.graph import PuzzleTile


class NetPuzzle:
    """Handles core NetWalk game logic (DFS generation, BFS power, Greedy AI)."""

    def __init__(self, size=5):
        self.size = size
        self.grid = [
            [
                PuzzleTile(is_power=(i == size // 2 and j == size // 2))
                for j in range(size)
            ]
            for i in range(size)
        ]
        self.active = [[False] * size for _ in range(size)]

        self._generate_solution()
        self.solution_state = [
            [copy.deepcopy(self.grid[i][j].connections) for j in range(size)]
            for i in range(size)
        ]
        self._shuffle_tiles()
        self._compute_active()

    def _generate_solution(self):
        """Generate a solved spanning-tree puzzle using DFS."""
        generate_solution_dfs(self.grid, self.size)

    def _shuffle_tiles(self):
        """Randomly rotate non-power tiles to scramble the puzzle."""
        shuffle_tiles(self.grid)

    def _compute_active(self):
        """Recompute powered tiles from the center source using BFS."""
        self.active = compute_active_bfs(self.grid, self.size)

    def rotate_tile(self, i, j):
        """Rotate the selected tile clockwise and recompute power flow."""
        self.grid[i][j].rotate_clockwise()
        self._compute_active()

    def is_solved(self):
        """Return True when every tile in the grid is powered."""
        return all(all(row) for row in self.active)

    def computer_move(self):
        """Perform one greedy computer rotation and update power propagation."""
        if greedy_computer_move(self.grid, self.size, self.solution_state):
            self._compute_active()
