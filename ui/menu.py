"""Main menu screen for NETWALK – Human vs Computer."""

import tkinter as tk
from tkinter import messagebox

from ui.components import THEME, create_menu_button

RULES_TEXT = """
        ----- NETWALK – Rules & Regulations -----
        1. Game board: N x N grid of tiles.
        2. Center tile: Power source (cannot be rotated).
        3. Tile connections: N, E, S, W.
        4. Rotation: Clockwise 90 deg.
        5. Power flow: Matching connections between tiles.
        6. Power spread: BFS from source.
        7. Active tile: Connected to source.
        8. Turns: Human first, then computer (greedy).
        9. Win condition: All tiles lit up.
        """


def parse_grid_size(raw_value, min_size=3, max_size=15, default_size=7):
    """Parse and clamp user-entered grid size between min_size and max_size."""
    try:
        size = int(raw_value)
        if size < min_size:
            return min_size
        if size > max_size:
            return max_size
        return size
    except (TypeError, ValueError):
        return default_size


class MainMenu:
    """Renders the main menu with grid size selection, rules, and exit controls."""

    def __init__(self, parent, on_play, on_exit):
        self.parent = parent
        self.on_play = on_play
        self.on_exit = on_exit
        self.size_entry = None
        self._build()

    def _build(self):
        bg = THEME["bg_dark"]
        font = THEME["font_family"]

        tk.Label(
            self.parent,
            text="N E T W A L K",
            font=(font, 48, "bold"),
            fg=THEME["title_fg"],
            bg=bg,
        ).pack(pady=(50, 10))

        tk.Label(
            self.parent,
            text="23CSE211 - Design and Analysis of Algorithms",
            font=(font, 14),
            fg=THEME["subtitle_fg"],
            bg=bg,
        ).pack(pady=5)

        tk.Label(
            self.parent,
            text="Group No: 05",
            font=(font, 12, "bold"),
            fg=THEME["accent_gold"],
            bg=bg,
        ).pack(pady=5)

        params_frame = tk.Frame(self.parent, bg=THEME["bg_panel"], pady=20, padx=40)
        params_frame.pack(pady=40)

        tk.Label(
            params_frame,
            text="Enter Grid Size (N x N):",
            font=(font, 14),
            fg="white",
            bg=THEME["bg_panel"],
        ).pack(side="left", padx=10)

        self.size_entry = tk.Entry(
            params_frame,
            width=5,
            font=(font, 14, "bold"),
            justify="center",
        )
        self.size_entry.insert(0, "7")
        self.size_entry.pack(side="left", padx=10)

        btn_frame = tk.Frame(self.parent, bg=bg)
        btn_frame.pack(pady=20)

        create_menu_button(
            btn_frame, "PLAY GAME", THEME["accent_cyan"], self._handle_play
        ).pack(pady=10, fill="x")
        create_menu_button(
            btn_frame, "RULES", THEME["accent_gold"], self.show_rules
        ).pack(pady=10, fill="x")
        create_menu_button(
            btn_frame, "EXIT", THEME["accent_red"], self.on_exit
        ).pack(pady=10, fill="x")

    def _handle_play(self):
        size = parse_grid_size(self.size_entry.get())
        self.on_play(size)

    @staticmethod
    def show_rules():
        """Display the NetWalk rules popup dialog."""
        messagebox.showinfo("Rules", RULES_TEXT)
