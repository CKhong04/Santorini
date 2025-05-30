"""
The Tutorial class provides an overview of the logic required to execute a
tutorial mode within the Santorini game.

Created by: Carissa Khong, 33111065
Date last updated: 30/05/2025
"""

import tkinter as tk
from tkinter import messagebox
from tkmacosx import Button as B, SFrame

import Aesthetics.colours as c

class Tutorial():
    def __init__(self, window):
        self._window = window
        messagebox.showinfo("Welcome to Tutorial Mode!", "In Tutorial Mode, possible coordinates are highlighted. For more help, click the 'Help' button")
        btn_help = tk.Button(self._window, text="Help", command = self._open_help)
        size = self._window.getvar(name="board_size")
        btn_help.grid(row = size + 5, column = 0, columnspan=size, pady=20)
    
    def _open_help(self):
        #Create a new window for the info screen.
        self._help_window = tk.Toplevel(self._window)
        self._help_window.title("More Information")
        self._help_window.geometry("500x400")

        #Add labels to welcome the player.
        lbl_welcome = tk.Label(self._help_window, text = "Welcome to the Help screen!", font = c.HEADING_FONT)
        lbl_nav_info = tk.Label(self._help_window, text = "Click on the relevant button to learn more.", font = c.BODY_FONT)
        #Place the initial two labels in the widget.
        lbl_welcome.grid(row = 0, column = 0, pady = 10)
        lbl_nav_info.grid(row = 1, column = 0, pady = (0, 20))
        self._create_buttons()

    """
    _create_button() is used to create the buttons to expand the section the
    player wants help with. It then puts all the buttons into the grid.
    """
    def _create_buttons(self):
        #Create button variables
        self._setup_var = 0
        self._turn_var = 0
        self._ending_var = 0
        self._god_card_var = 0

        #Create Buttons
        self._btn_setup_info = B(self._help_window, text="Setup", command = self._setup_info)
        self._btn_turn_info = B(self._help_window, text="Your turn", command = self._turn_info)
        self._btn_ending_info = B(self._help_window, text="Winning/Losing the game", command = self._ending_info)
        self._btn_god_info = B(self._help_window, text="Using god cards", command = self._god_card_info)

        #Place in grid
        self._btn_setup_info.grid(row = 2, column = 0, sticky= "w")
        self._btn_turn_info.grid(row = 4, column = 0, sticky = "w")
        self._btn_ending_info.grid(row = 11, column = 0, sticky = "w")
        self._btn_god_info.grid(row = 14, column = 0, sticky = "w")
    
    def _setup_info(self):
        if self._setup_var == 0:
            self._btn_setup_info.configure(bg = c.BTN_CLICK_COLOUR)
            #Create message describing how setup works
            self._msg_setup = tk.Message(self._help_window, width = 450, padx = 20,
                text="First, each player picks a shape and a colour, which they will use throughout the game.\n\nA god card is randomly assigned to each player, with the description of their powers. The game then randomly places each player's workers on the board. Each player gets two workers.\n\nIf playing in Normal Mode, the length of the timer is chosen!")
            self._msg_setup.grid(row=3, column = 0)
            self._setup_var = 1
        else:
            self._btn_setup_info.configure(bg = c.BTN_NORMAL_COLOUR)
            self._msg_setup.destroy()
            self._setup_var = 0

    def _turn_info(self):
        if self._turn_var == 0:
            self._btn_turn_info.configure(bg = c.BTN_CLICK_COLOUR)
            #Message describing the turn logic
            self._msg_turn = tk.Message(self._help_window, width = 450, padx = 20,
                text = "If playing in Tutorial mode, you can disregard the following paragraph.\n\nAt the start of each turn, your timer will start/continue. The timer swaps to your opponent automatically once you have finished your turn.\n\nThere are two phases to your turn, these are the Move and Build phases.")
            #Describe the Movement phase
            self._lbl_move = tk.Label(self._help_window, text = "Moving", font = c.SUBHEADING_FONT)
            self._msg_move = tk.Message(self._help_window, width = 450, padx = 20,
                text = "Click on one of your workers. In tutorial mode, the game will show you which coordinates are eligible to be moved to.\n\nYou can move to an adjacent space:\n\t\u2022On the same level your worker is currently on\n\t\u2022Down any number of levels, or\n\t\u2022 Up one level from what you are on (ie. Level 1 to 2)\n\nThe game shows the number of levels by the number of '*' displayed on the coordinate.\n\nIf the tower has a dome on it (the blue circle), you cannot move onto it.\n\nIf you make an invalid move, the game will prompt you to start the move phase again.")
            #Describe the Building phase
            self._lbl_build = tk.Label(self._help_window, text = "Building", font = c.SUBHEADING_FONT)
            self._msg_build = tk.Message(self._help_window, width = 450, padx = 20,
                text = "Using the same worker you selected in the move phase, you can now build in an adjacent coordinate (shown through highlighting in Tutorial mode).\n\nYou can build on:\n\t\u2022An unoccupied space\n\t\u2022An existing tower which does not have a dome on it.\nYou cannot build on a space that is occupied by another worker.\n\nLike moving, the game will start the build phase again if you try to make an invalid build.")
            
            #Add the widgets onto the information screen
            self._msg_turn.grid(row = 5, column = 0)
            self._lbl_move.grid(row = 6, column = 0)
            self._msg_move.grid(row = 7, column = 0)
            self._lbl_build.grid(row = 8, column = 0)
            self._msg_build.grid(row = 9, column = 0)

            self._turn_var = 1
        else:
            self._btn_turn_info.configure(bg = c.BTN_NORMAL_COLOUR)
            self._msg_turn.destroy()
            self._turn_var = 0
        
    def _ending_info(self):
        if self._ending_var == 0:
            self._btn_ending_info.configure(bg = c.BTN_CLICK_COLOUR)
            #A message to describe how the game can be won/lost
            self._msg_ending = tk.Message(self._help_window, width = 450, padx = 20,
                text = "")
            self._ending_var = 1
        else:
            self._btn_ending_info.configure(bg = c.BTN_NORMAL_COLOUR)
            #Close 
            self._ending_var = 0

    def _god_card_info(self):
        if self._god_card_var == 0:
            self._btn_god_info.configure(bg = c.BTN_CLICK_COLOUR)
            #logic
            self._god_card_var = 1
        else:
            self._btn_god_info.configure(bg = c.BTN_NORMAL_COLOUR)
            #Close 
            self._god_card_var = 0
