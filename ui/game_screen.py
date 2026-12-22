"""Gameplay screen managing turns, board rendering, and status updates."""

import tkinter as tk

from core.puzzle import NetPuzzle
from netwalk_board_component.board import NetwalkBoard
from ui.components import THEME, create_header_button


class GameScreen:
    """Controls active Human vs Computer gameplay on the Tkinter canvas."""

    def __init__(self, root, parent, size, on_main_menu, cell_size=70):
        self.root = root
        self.parent = parent
        self.size = size
        self.on_main_menu = on_main_menu
        self.cell_size = cell_size

        self.game = NetPuzzle(self.size)
        self.turn = "Human"
        self.winner = None
        self.board = None
        self.status = None

        self._build()
        self.draw()

    def _build(self):
        font = THEME["font_family"]

        header = tk.Frame(self.parent, bg=THEME["header_bg"], pady=10)
        header.pack(fill="x")

        create_header_button(
            header, "← MAIN MENU", "#4f46e5", "#4338ca", self.on_main_menu
        ).pack(side="left", padx=10)

        tk.Label(
            header,
            text="NETWALK",
            font=(font, 20, "bold"),
            fg=THEME["bg_dark"],
            bg=THEME["header_bg"],
        ).pack(side="left", padx=20)

        create_header_button(
            header, "NEW GAME", "#10b981", "#059669", self.reset_game
        ).pack(side="right", padx=10)

        canvas_frame = tk.Frame(self.parent, bg=THEME["bg_dark"])
        canvas_frame.pack(pady=10)

        self.board = NetwalkBoard(
            canvas_frame,
            size=self.size,
            cell_size=self.cell_size,
            on_tile_click=self.human_turn,
        )

        self.status = tk.Label(
            self.parent,
            font=(font, 14, "bold"),
            fg=THEME["status_fg"],
            bg=THEME["bg_dark"],
            text="Turn: HUMAN",
        )
        self.status.pack(pady=10)

    def reset_game(self):
        """Start a fresh puzzle with the same grid size."""
        self.game = NetPuzzle(self.size)
        self.turn = "Human"
        self.winner = None
        self.draw()

    def draw(self):
        """Render the board state and update the turn/winner status label."""
        self.board.render(self.game.grid, self.game.active)

        if self.game.is_solved():
            self.status.config(
                text=f"WINNER : {self.winner}", fg=THEME["accent_cyan"]
            )
        else:
            self.status.config(
                text=f"Turn : {self.turn}", fg=THEME["status_fg"]
            )

    def human_turn(self, i, j):
        """Handle a human tile click, rotate it, and schedule the computer turn."""
        if self.game.is_solved() or self.turn != "Human":
            return
        if self.game.grid[i][j].is_power:
            return

        self.game.rotate_tile(i, j)

        if self.game.is_solved():
            self.winner = "HUMAN"
            self.draw()
            return

        self.turn = "Computer"
        self.draw()
        self.root.after(500, self.computer_turn)

    def computer_turn(self):
        """Execute one greedy computer move and return control to the human."""
        if self.game.is_solved():
            return

        self.game.computer_move()

        if self.game.is_solved():
            self.winner = "COMPUTER"
            self.draw()
            return

        self.turn = "Human"
        self.draw()
