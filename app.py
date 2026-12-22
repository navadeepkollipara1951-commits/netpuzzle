"""Main application entry point for NETWALK – Human vs Computer."""

import tkinter as tk

from ui.components import THEME
from ui.game_screen import GameScreen
from ui.menu import MainMenu


class NetGameUI:
    """Top-level Tkinter controller switching between MainMenu and GameScreen."""

    def __init__(self, root):
        self.root = root
        self.cell_size = 70

        self.root.title("NETWALK – Human vs Computer (DAA)")
        self.root.configure(bg=THEME["bg_dark"])

        self.current_frame = None
        self.active_screen = None
        self.show_menu()

    def clear_screen(self):
        """Destroy the current frame and prepare a fresh container."""
        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = tk.Frame(self.root, bg=THEME["bg_dark"])
        self.current_frame.pack(fill="both", expand=True)

    def show_menu(self):
        """Display the main menu screen."""
        self.clear_screen()
        self.active_screen = MainMenu(
            self.current_frame,
            on_play=self.launch_game,
            on_exit=self.root.quit,
        )

    def launch_game(self, size):
        """Launch the gameplay screen for an N x N grid."""
        self.clear_screen()
        self.active_screen = GameScreen(
            self.root,
            self.current_frame,
            size=size,
            on_main_menu=self.show_menu,
            cell_size=self.cell_size,
        )


def main():
    """Initialize Tkinter root window and start the NetWalk application."""
    root = tk.Tk()
    root.geometry("900x800")
    NetGameUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
