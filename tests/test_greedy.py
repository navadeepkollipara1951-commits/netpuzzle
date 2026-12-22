"""Unit tests for the Greedy + degree-sorting computer strategy."""

import unittest

from core.algorithms import greedy_computer_move
from core.graph import PuzzleTile
from core.puzzle import NetPuzzle


class TestGreedyComputerMove(unittest.TestCase):
    """Verify Greedy computer move prioritization and puzzle solving."""

    def test_prioritizes_higher_degree_tile_first(self):
        size = 3
        grid = [
            [PuzzleTile(is_power=(i == 1 and j == 1)) for j in range(size)]
            for i in range(size)
        ]
        solution = [[set() for _ in range(size)] for _ in range(size)]

        # Leaf tile (degree 1) at (0, 0)
        solution[0][0] = {"S"}
        grid[0][0].connections = {"E"}

        # Junction tile (degree 3) at (0, 1)
        solution[0][1] = {"N", "E", "S"}
        grid[0][1].connections = {"E", "S", "W"}

        moved = greedy_computer_move(grid, size, solution)
        self.assertTrue(moved)
        # (0, 1) has higher degree (3 > 1), so it must be rotated first.
        self.assertEqual(grid[0][1].connections, {"S", "W", "N"})
        self.assertEqual(grid[0][0].connections, {"E"})

    def test_greedy_solves_scrambled_puzzle(self):
        for size in (3, 5, 7):
            puzzle = NetPuzzle(size)
            moves = 0
            max_moves = size * size * 4
            while not puzzle.is_solved() and moves < max_moves:
                puzzle.computer_move()
                moves += 1
            self.assertTrue(puzzle.is_solved())

    def test_returns_false_when_already_solved(self):
        size = 3
        grid = [
            [PuzzleTile(is_power=(i == 1 and j == 1)) for j in range(size)]
            for i in range(size)
        ]
        solution = [[set() for _ in range(size)] for _ in range(size)]
        self.assertFalse(greedy_computer_move(grid, size, solution))


if __name__ == "__main__":
    unittest.main()
