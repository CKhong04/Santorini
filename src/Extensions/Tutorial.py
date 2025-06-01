"""
The Tutorial class provides an overview of the logic required to execute a
tutorial mode within the Santorini game. It provides the backbone behind the
screen players can go to for more information about the game mechanics.

Created by: Carissa Khong, 33111065
Date last updated: 01/06/2025
"""

import tkinter as tk
from tkinter import messagebox
from tkmacosx import Button as B, SFrame

import Aesthetics.colours as c

class Tutorial():
    def __init__(self, window):
        self._window = window
        messagebox.showinfo("Welcome to Tutorial Mode!", "In Tutorial Mode, possible coordinates are highlighted. Look out for hints in italics!")
        btn_help = tk.Button(self._window, text="Help", command = self._open_help)
        size = self._window.getvar(name="board_size")
        btn_help.grid(row = size + 7, column = 0, columnspan=size, pady=20)
    
    """
    _open_help() creates a Toplevel widget for displaying all of the extra
    infomration. It creates widgets to help with this, then calls 
    _create_frames.
    """
    def _open_help(self):
        #Create a new window for the info screen.
        self._help_window = tk.Toplevel(self._window)
        self._help_window.title("More Information")
        self._help_window.geometry("500x400")

        self._frame = SFrame(self._help_window)
        #Create a 'close' button
        btn_close = B(self._frame, text = "Close", bg = c.BTN_CLOSE, fg = "white", command = self._close)
        btn_close.pack(anchor = "ne", pady = 5, padx = 5)
        #Add labels to welcome the player.
        lbl_welcome = tk.Label(self._frame, text = "Welcome to the Help screen!", font = c.HEADING_FONT)
        lbl_nav_info = tk.Label(self._frame, text = "Click on the relevant button to learn more.", font = c.BODY_FONT)
        #Place the initial two labels in the widget.
        lbl_welcome.pack(pady=10)
        lbl_nav_info.pack()
        self._create_frames()

    """_close() is used to close the help window."""
    def _close(self):
        self._help_window.destroy()

    """
    _create_frames() is used to create all of the frames which the widgets will
    be contained in, adding them into the overall frame created prior.
    """
    def _create_frames(self):
        #Create frames for each set
        self._frame_setup = SFrame(self._frame, scrollbarwidth = 5, width = 480, height = 30)
        self._frame_turn = SFrame(self._frame, scrollbarwidth = 5, width = 480, height = 30)
        self._frame_ending = SFrame(self._frame, scrollbarwidth = 5, width = 480, height = 30)
        self._frame_god_card = SFrame(self._frame, scrollbarwidth = 5, width = 480, height = 30)

        self._frame_setup.pack(pady = 5)
        self._frame_turn.pack(pady = 5)
        self._frame_ending.pack(pady = 5)
        self._frame_god_card.pack(pady = 5)

        #Call grid_propagate to affect change to the height/width of the frames
        self._frame_setup.grid_propagate(0)
        self._frame_turn.grid_propagate(0)
        self._frame_ending.grid_propagate(0)
        self._frame_god_card.grid_propagate(0)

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
        self._btn_setup_info = B(self._frame_setup, text="Setup", command = self._setup_info)
        self._btn_turn_info = B(self._frame_turn, text="Your turn", command = self._turn_info)
        self._btn_ending_info = B(self._frame_ending, text="Winning/Losing the game", command = self._ending_info)
        self._btn_god_info = B(self._frame_god_card, text="Using god cards", command = self._god_card_info)

        #Place into their frames
        self._btn_setup_info.pack()
        self._btn_turn_info.pack()
        self._btn_ending_info.pack()
        self._btn_god_info.pack()

        self._frame.pack(expand=1, fill='both')
    
    """
    _setup_info() contains the logic and UI elements to explain the beginning
    of the game to players.
    """
    def _setup_info(self):
        if self._setup_var == 0:
            self._btn_setup_info.configure(bg = c.BTN_CLICK_COLOUR)
            #Change the height of the frame to display more text
            self._frame_setup.configure(height = 170)
            self._frame_setup.grid_propagate(0)
            #Create message describing how setup works
            self._msg_setup = tk.Message(self._frame_setup, width = 450, padx = 20,
                text="First, each player picks a shape and a colour, which they will use throughout the game.\n\nA god card is randomly assigned to each player, with the description of their powers. The game then randomly places each player's workers on the board. Each player gets two workers.\n\nIf playing in Normal Mode, the length of the timer is chosen!")
            self._msg_setup.pack()
            self._setup_var = 1
        else:
            #Reset the height of the frame
            self._frame_setup.configure(height = 30)
            self._frame_setup.grid_propagate(0)
            self._msg_setup.destroy()
            self._btn_setup_info.configure(bg = c.BTN_NORMAL_COLOUR)
            self._setup_var = 0

    """
    _turn_info() governs the UI elements for showing players how each turn
    works, including both the moving and building phases.
    """
    def _turn_info(self):
        if self._turn_var == 0:
            #Increase the height of the frame to see more text.
            self._frame_turn.configure(height = 300)
            self._frame_turn.grid_propagate(0)
            self._list_turn_widgets = []
            self._btn_turn_info.configure(bg = c.BTN_CLICK_COLOUR)
            
            #Create all the relevant widgets for this.
            self._turn_create_widgets()

            #Add the widgets onto the information screen
            for widget in self._list_turn_widgets:
                widget.pack()

            self._turn_var = 1
        else:
            #Reset the height of the frame
            self._btn_turn_info.configure(bg = c.BTN_NORMAL_COLOUR)
            self._frame_turn.configure(height = 30)
            self._frame_turn.grid_propagate(0)
            #Destroy all of the widgets.
            for widget in self._list_turn_widgets:
                widget.destroy()
            self._turn_var = 0
    
    """
    _turn_create_widgets() helps _turn_info(), generating the Message and Label
    widgets used for describing the turn functionality.
    """
    def _turn_create_widgets(self):
        #Message describing the turn logic
        self._msg_turn = tk.Message(self._frame_turn, width = 450, padx = 20,
            text = "If playing in Tutorial mode, you can disregard the following paragraph.\n\nAt the start of each turn, your timer will start/continue. The timer swaps to your opponent automatically once you have finished your turn.\n\nThere are two phases to your turn, these are the Move and Build phases.")
        self._list_turn_widgets.append(self._msg_turn)
        #Describe the Movement phase
        self._lbl_move = tk.Label(self._frame_turn, text = "Moving", font = c.SUBHEADING_FONT)
        self._list_turn_widgets.append(self._lbl_move)
        self._msg_move = tk.Message(self._frame_turn, width = 450, padx = 20,
            text = "Click on one of your workers. In tutorial mode, the game will show you which coordinates are eligible to be moved to.\n\nYou can move to an adjacent space:\n\t\u2022On the same level your worker is currently on\n\t\u2022Down any number of levels, or\n\t\u2022 Up one level from what you are on (ie. Level 1 to 2)\n\nThe game shows the number of levels by the number of '*' displayed on the coordinate.\n\nIf the tower has a dome on it (the blue circle), you cannot move onto it.\n\nIf you make an invalid move, the game will prompt you to start the move phase again.")
        self._list_turn_widgets.append(self._msg_move)
        #Describe the Building phase
        self._lbl_build = tk.Label(self._frame_turn, text = "Building", font = c.SUBHEADING_FONT)
        self._list_turn_widgets.append(self._lbl_build)
        self._msg_build = tk.Message(self._frame_turn, width = 450, padx = 20,
            text = "Using the same worker you selected in the move phase, you can now build in an adjacent coordinate (shown through highlighting in Tutorial mode).\n\nYou can build on:\n\t\u2022An unoccupied space\n\t\u2022An existing tower which does not have a dome on it.\nYou cannot build on a space that is occupied by another worker.\n\nLike moving, the game will start the build phase again if you try to make an invalid build.")
        self._list_turn_widgets.append(self._msg_build)

    """
    _ending_info() manages the widgets used for explaining how the game can
    end.
    """ 
    def _ending_info(self):
        if self._ending_var == 0:
            self._btn_ending_info.configure(bg = c.BTN_CLICK_COLOUR)
            #Amend the frame height
            self._frame_ending.configure(height = 120)
            self._frame_ending.grid_propagate(0)
            #A message to describe how the game can be won/lost
            self._msg_ending = tk.Message(self._frame_ending, width = 450, padx = 20,
                text = "You win the game if one of your workers ascends to a level-3 tower during their move!\n\nIf you are stuck and cannot move in your turn, you lose the game.\n\nIf you are playing in Normal Mode, you can also lose if your timer runs out.")
            self._msg_ending.pack()
            self._ending_var = 1
        else:
            self._btn_ending_info.configure(bg = c.BTN_NORMAL_COLOUR)
            #Revise the frame height
            self._frame_ending.configure(height = 30)
            self._frame_ending.grid_propagate(0)
            #Remove the message
            self._msg_ending.destroy()
            self._ending_var = 0

    """
    _god_card_info() provides the player with information about the god cards.
    """
    def _god_card_info(self):
        if self._god_card_var == 0:
            self._btn_god_info.configure(bg = c.BTN_CLICK_COLOUR)
            #Amend frame height
            self._frame_god_card.configure(height = 200)
            self._frame_god_card.grid_propagate(0)
            #Message to describe the god cards
            self._msg_god_card = tk.Message(self._frame_god_card, width = 450, padx = 20,
                text = "god cards provide a way to bend some of the game's rules. They are only used in Normal Mode. On every turn, if you meet the conditions, you can choose to use your god card power.\n\nThere are three possible god cards which can be randomly assigned in this game:\n\n\t\u2022Artemis - Is activated during the Move phase. A Worker can move one additional time, however, it cannot move back to its initial space!\n\t\u2022Demeter - Is activated during the Build phase, A Worker can build an additional time but not on the same space!\n\t\u2022Triton - Is activated during the Move phase. Whenever a Worker moves to a perimeter space, you can immediately move again.")
            self._msg_god_card.pack()
            self._god_card_var = 1
        else:
            self._btn_god_info.configure(bg = c.BTN_NORMAL_COLOUR)
            #Reduce the frame height back
            self._frame_god_card.configure(height = 30)
            self._frame_god_card.propagate(0)
            #Remove the god card information.
            self._msg_god_card.destroy()
            self._god_card_var = 0
