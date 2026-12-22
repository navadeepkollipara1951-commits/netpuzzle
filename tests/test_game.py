"""Unit tests for tile rotation, game state, and UI input helpers."""

import unittest

from core.graph import PuzzleTile, rotate_set
from core.puzzle import NetPuzzle
from ui.menu import parse_grid_size


class TestGameMechanics(unittest.TestCase):
    """Verify PuzzleTile, NetPuzzle state transitions, and input parsing."""

    def test_rotate_set_clockwise(self):
        self.assertEqual(rotate_set({"N", "E"}), {"E", "S"})
        self.assertEqual(rotate_set({"W"}), {"N"})

    def test_tile_four_rotations_restore_original(self):
        tile = PuzzleTile(connections={"N", "E"})
        for _ in range(4):
            tile.rotate_clockwise()
        self.assertEqual(tile.connections, {"N", "E"})

    def test_center_power_tile_invariant(self):
        puzzle = NetPuzzle(5)
        self.assertTrue(puzzle.grid[2][2].is_power)
        self.assertTrue(puzzle.active[2][2])
        self.assertEqual(puzzle.grid[2][2].connections, puzzle.solution_state[2][2])

    def test_rotate_tile_changes_connections_and_recomputes(self):
        puzzle = NetPuzzle(5)
        before = set(puzzle.grid[0][0].connections)
        puzzle.rotate_tile(0, 0)
        self.assertEqual(puzzle.grid[0][0].connections, rotate_set(before))

    def test_parse_grid_size_clamping(self):
        self.assertEqual(parse_grid_size("1"), 3)
        self.assertEqual(parse_grid_size("20"), 15)
        self.assertEqual(parse_grid_size("7"), 7)
        self.assertEqual(parse_grid_size("abc"), 7)


if __name__ == "__main__":
    unittest.main()
