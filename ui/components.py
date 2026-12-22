"""Shared theme constants and reusable Tkinter UI button builders."""

import tkinter as tk

THEME = {
    "bg_dark": "#0f172a",
    "bg_panel": "#1e293b",
    "header_bg": "#87CEEB",
    "title_fg": "#38bdf8",
    "subtitle_fg": "#94a3b8",
    "accent_gold": "#fbbf24",
    "accent_cyan": "#00ffcc",
    "accent_red": "#ef4444",
    "status_fg": "#e5e7eb",
    "font_family": "Segoe UI",
}


def create_menu_button(parent, text, color, command):
    """Create a styled main-menu action button."""
    return tk.Button(
        parent,
        text=text,
        font=(THEME["font_family"], 12, "bold"),
        bg=color,
        fg=THEME["bg_dark"],
        activebackground="white",
        width=20,
        pady=5,
        command=command,
    )


def create_header_button(parent, text, bg, active_bg, command):
    """Create a compact navigation/action button for the game header bar."""
    return tk.Button(
        parent,
        text=text,
        bg=bg,
        fg="white",
        font=(THEME["font_family"], 10, "bold"),
        activebackground=active_bg,
        activeforeground="white",
        padx=10,
        command=command,
    )
