"""Graph constants and vertex representation for the NetWalk grid."""

# DIRS maps each cardinal direction to a (row_delta, col_delta) movement.
DIRS = {
    "N": (-1, 0),
    "E": (0, 1),
    "S": (1, 0),
    "W": (0, -1),
}

# OPPOSITE maps each direction to its matching neighbor port for undirected edges.
OPPOSITE = {
    "N": "S",
    "E": "W",
    "S": "N",
    "W": "E",
}

# ROTATE_MAP defines 90-degree clockwise rotation of directions.
ROTATE_MAP = {
    "N": "E",
    "E": "S",
    "S": "W",
    "W": "N",
}


def rotate_set(connections):
    """Rotate all directions in a tile clockwise by 90 degrees."""
    return {ROTATE_MAP[d] for d in connections}


class PuzzleTile:
    """Represents a single tile (vertex) in the NetWalk grid."""

    def __init__(self, connections=None, is_power=False):
        self.connections = set(connections) if connections else set()
        self.is_power = is_power

    def rotate_clockwise(self):
        """Rotate this tile clockwise by 90 degrees."""
        self.connections = rotate_set(self.connections)
