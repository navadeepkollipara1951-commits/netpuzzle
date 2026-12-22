"""Unit tests for BFS power propagation."""

import unittest

from core.algorithms import compute_active_bfs
from core.graph import PuzzleTile


class TestBFSPowerPropagation(unittest.TestCase):
    """Verify BFS power propagation from the center source."""

    def _empty_grid(self, size=3):
        return [
            [
                PuzzleTile(is_power=(i == size // 2 and j == size // 2))
                for j in range(size)
            ]
            for i in range(size)
        ]

    def test_center_is_always_active(self):
        grid = self._empty_grid(3)
        active = compute_active_bfs(grid, 3)
        self.assertTrue(active[1][1])
        self.assertEqual(sum(sum(1 for cell in row if cell) for row in active), 1)

    def test_connected_chain_propagates_power(self):
        grid = self._empty_grid(3)
        grid[1][1].connections = {"N"}
        grid[0][1].connections = {"S", "E"}
        grid[0][2].connections = {"W"}
        # Tile (2, 1) points N toward center, but center has no S connection.
        grid[2][1].connections = {"N"}

        active = compute_active_bfs(grid, 3)
        self.assertTrue(active[1][1])
        self.assertTrue(active[0][1])
        self.assertTrue(active[0][2])
        self.assertFalse(active[2][1])


if __name__ == "__main__":
    unittest.main()
