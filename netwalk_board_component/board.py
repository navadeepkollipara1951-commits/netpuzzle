"""Tkinter canvas component for rendering the NetWalk grid and handling clicks."""

import tkinter as tk


class NetwalkBoard:
    """Manages the NetWalk grid canvas, tile rendering, and click mapping."""

    ACTIVE_COLOR = "#38bdf8"
    INACTIVE_COLOR = "#475569"
    LEAF_INACTIVE_COLOR = "#2563eb"
    POWER_COLOR = "#ef4444"
    CELL_BG = "#020617"
    CELL_OUTLINE = "#1e293b"
    CANVAS_BG = "#87CEEB"

    def __init__(self, parent, size, cell_size=70, on_tile_click=None):
        self.size = size
        self.cell_size = cell_size
        self.on_tile_click = on_tile_click

        self.canvas = tk.Canvas(
            parent,
            width=self.size * self.cell_size,
            height=self.size * self.cell_size,
            bg=self.CANVAS_BG,
            highlightthickness=0,
        )
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self._handle_click)

    def get_cell_coords(self, x, y):
        """Convert canvas pixel coordinates (x, y) into grid indices (row, col)."""
        return y // self.cell_size, x // self.cell_size

    def _handle_click(self, event):
        """Dispatch valid in-bounds grid clicks to the registered callback."""
        if self.on_tile_click is None:
            return
        i, j = self.get_cell_coords(event.x, event.y)
        if 0 <= i < self.size and 0 <= j < self.size:
            self.on_tile_click(i, j)

    def render(self, grid, active):
        """Draw all grid tiles, connections, power source, and endpoints."""
        self.canvas.delete("all")
        cell = self.cell_size
        half = cell // 2

        for i in range(self.size):
            for j in range(self.size):
                x0, y0 = j * cell, i * cell
                x1, y1 = x0 + cell, y0 + cell

                self.canvas.create_rectangle(
                    x0 + 2,
                    y0 + 2,
                    x1 - 2,
                    y1 - 2,
                    fill=self.CELL_BG,
                    outline=self.CELL_OUTLINE,
                )

                tile = grid[i][j]
                cx, cy = x0 + half, y0 + half
                is_active = active[i][j]

                for d in tile.connections:
                    if d == "N":
                        x2, y2 = cx, y0
                    elif d == "S":
                        x2, y2 = cx, y1
                    elif d == "W":
                        x2, y2 = x0, cy
                    else:
                        x2, y2 = x1, cy

                    line_color = self.ACTIVE_COLOR if is_active else self.INACTIVE_COLOR
                    self.canvas.create_line(cx, cy, x2, y2, fill=line_color, width=4)

                if tile.is_power:
                    self.canvas.create_oval(
                        cx - 7, cy - 7, cx + 7, cy + 7, fill=self.POWER_COLOR, outline=""
                    )
                elif len(tile.connections) == 1:
                    node_color = self.ACTIVE_COLOR if is_active else self.LEAF_INACTIVE_COLOR
                    self.canvas.create_rectangle(
                        cx - 7, cy - 7, cx + 7, cy + 7, fill=node_color, outline=""
                    )
                else:
                    node_color = self.ACTIVE_COLOR if is_active else self.INACTIVE_COLOR
                    self.canvas.create_oval(
                        cx - 6, cy - 6, cx + 6, cy + 6, fill=node_color, outline=""
                    )
