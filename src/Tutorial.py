"""
The Tutorial class provides an overview of the logic required to execute a
tutorial mode within the Santorini game.

Created by: Carissa Khong, 33111065
Date last updated: 30/05/2025
"""

import tkinter as tk
from tkinter import messagebox

class Tutorial():
    def __init__(self, window):
        self.window = window
        messagebox.showinfo("Welcome to Tutorial Mode!", "In Tutorial Mode, possible coordinates are highlighted. For more help, click the 'Help' button")
        self._btn_help = tk.Button(self.window, text="Help", command = self._open_help)
        size = self.window.getvar(name="board_size")
        self._btn_help.grid(row = size + 5, column = 0, columnspan=size, pady=20)
    
    def _open_help(self):
        help_window = tk.Toplevel(self.window)
        help_window.title("More Information")
        help_window.geometry("400x300")

        #
