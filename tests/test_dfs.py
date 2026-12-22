"""Unit tests for DFS spanning-tree puzzle generation."""

import unittest

from core.algorithms import compute_active_bfs, generate_solution_dfs
from core.graph import DIRS, OPPOSITE, PuzzleTile


class TestDFSPuzzleGeneration(unittest.TestCase):
    """Verify DFS generates valid connected spanning-tree puzzles."""

    def _make_grid(self, size):
        return [
            [
                PuzzleTile(is_power=(i == size // 2 and j == size // 2))
                for j in range(size)
            ]
            for i in range(size)
        ]

    def test_spanning_tree_all_tiles_reachable(self):
        for size in (3, 5, 7):
            grid = self._make_grid(size)
            generate_solution_dfs(grid, size)
            active = compute_active_bfs(grid, size)
            self.assertTrue(
                all(all(row) for row in active),
                f"Expected all tiles to be reachable for {size}x{size}",
            )

    def test_spanning_tree_edge_count_and_symmetry(self):
        size = 5
        grid = self._make_grid(size)
        generate_solution_dfs(grid, size)

        directed_edges = 0
        for i in range(size):
            for j in range(size):
                for d in grid[i][j].connections:
                    ni, nj = i + DIRS[d][0], j + DIRS[d][1]
                    self.assertTrue(0 <= ni < size and 0 <= nj < size)
                    self.assertIn(OPPOSITE[d], grid[ni][nj].connections)
                    directed_edges += 1

        # A spanning tree on N^2 vertices has exactly N^2 - 1 undirected edges.
        self.assertEqual(directed_edges // 2, size * size - 1)


if __name__ == "__main__":
    unittest.main()
