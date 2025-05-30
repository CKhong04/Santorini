"""
The Tutorial class provides an overview of the logic required to execute a
tutorial mode within the Santorini game.

Created by: Carissa Khong, 33111065
Date last updated: 30/05/2025
"""

import tkinter as tk
from tkinter import messagebox
from tkmacosx import Button as B

import Aesthetics.colours as c

class Tutorial():
    def __init__(self, window):
        self._window = window
        messagebox.showinfo("Welcome to Tutorial Mode!", "In Tutorial Mode, possible coordinates are highlighted. For more help, click the 'Help' button")
        self._btn_help = tk.Button(self._window, text="Help", command = self._open_help)
        size = self._window.getvar(name="board_size")
        self._btn_help.grid(row = size + 5, column = 0, columnspan=size, pady=20)
    
    def _open_help(self):
        #Create a new window for the info screen.
        self._help_window = tk.Toplevel(self._window)
        self._help_window.title("More Information")
        self._help_window.geometry("400x300")

        #Add labels to welcome the player.
        lbl_welcome = tk.Label(self._help_window, text = "Welcome to the Help screen!", font = c.HEADING_FONT)
        lbl_nav_info = tk.Label(self._help_window, text = "Click on the relevant button to learn more.", font = c.BODY_FONT)
        #Place the initial two labels in the widget.
        lbl_welcome.grid(row = 0, column = 0)
        lbl_nav_info.grid(row = 1, column = 0)

        #Create the buttons to expand the section the player wants help with.
        self._btn_setup_info = B(self._help_window, text="Setup", command = self._setup_info)
        self._btn_starting_info = B(self._help_window, text="Beginning the game", command=self._starting_info)
        self._btn_turn_info = B(self._help_window, text="Your turn", command = self._turn_info)
        self._btn_ending_info = B(self._help_window, text="Winning/Losing the game", command = self._ending_info)
        self._btn_god_info = B(self._help_window, text="Using god cards", command = self._god_card_info)
    
    def _setup_info(self):
        pass

    def _starting_info(self):
        pass

    def _turn_info(self):
        pass
        
    def _ending_info(self):
        pass

    def _god_card_info(self):
        pass
