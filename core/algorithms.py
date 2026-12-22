"""Core DAA algorithms: DFS puzzle generation, BFS power propagation, and Greedy AI."""

from collections import deque
import random

from core.graph import DIRS, OPPOSITE


def generate_solution_dfs(grid, size):
    """Generate a fully connected spanning-tree puzzle using iterative DFS."""
    for row in grid:
        for tile in row:
            tile.connections.clear()

    visited = [[False] * size for _ in range(size)]
    cx = cy = size // 2
    visited[cx][cy] = True
    stack = [(cx, cy)]

    while stack:
        i, j = stack[-1]
        neighbors = []
        for d, (di, dj) in DIRS.items():
            ni, nj = i + di, j + dj
            if 0 <= ni < size and 0 <= nj < size and not visited[ni][nj]:
                neighbors.append((d, ni, nj))

        if not neighbors:
            stack.pop()
        else:
            d, ni, nj = random.choice(neighbors)
            grid[i][j].connections.add(d)
            grid[ni][nj].connections.add(OPPOSITE[d])
            visited[ni][nj] = True
            stack.append((ni, nj))


def shuffle_tiles(grid):
    """Randomly rotate non-power tiles 0 to 3 times to scramble the puzzle."""
    for row in grid:
        for tile in row:
            if tile.is_power:
                continue
            for _ in range(random.randint(0, 3)):
                tile.rotate_clockwise()


def compute_active_bfs(grid, size):
    """Compute which tiles receive power from the center using BFS."""
    active = [[False] * size for _ in range(size)]
    cx = cy = size // 2
    active[cx][cy] = True
    queue = deque([(cx, cy)])

    while queue:
        i, j = queue.popleft()
        for d in grid[i][j].connections:
            ni, nj = i + DIRS[d][0], j + DIRS[d][1]
            if 0 <= ni < size and 0 <= nj < size:
                if OPPOSITE[d] in grid[ni][nj].connections and not active[ni][nj]:
                    active[ni][nj] = True
                    queue.append((ni, nj))

    return active


def greedy_computer_move(grid, size, solution_state):
    """Execute a greedy computer move prioritizing higher-degree tiles via sorting."""
    tiles = []
    for i in range(size):
        for j in range(size):
            tiles.append((len(solution_state[i][j]), i, j))

    # Sort tiles by degree (descending)
    tiles.sort(reverse=True)

    for _, i, j in tiles:
        if not grid[i][j].is_power and grid[i][j].connections != solution_state[i][j]:
            grid[i][j].rotate_clockwise()
            return True

    return False
