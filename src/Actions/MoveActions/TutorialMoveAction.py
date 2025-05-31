"""
TutorialMoveAction contains the logic used when players are in Tutorial Mode.
It can highlight the possible movement squares and provide prompts to the user.

Created by: Carissa Khong, 33111065
Date last updated: 31/05/2025
"""

import tkinter as tk

from .MoveAction import MoveAction
from Aesthetics import colours

class TutorialMoveAction(MoveAction):

    def __init__(self, window, label, game_board, wait_var, player):
        super().__init__(window, label, game_board, wait_var, player)
        #Create an extra message for giving hints.
        self._msg_hint = tk.Message(window, text = "", font = colours.HINT_FONT, width = 300)
        size = window.getvar(name = "board_size")
        self._msg_hint.grid(row = size + 8, column = 0, columnspan = size)
        self._could_win = False

    """
    _worker_check() only needs to call _select_worker, it does not need other
    logic.
    """
    def _worker_check(self, selected_worker):
        self._select_worker()

    """
    _choose_coord() is an overriden method of the parent MoveAction abstract
    class. It highlights all the cells which are possible to move to.
    """
    def _choose_coord(self):
        self._coords = self.validation()
        #Set flag to False
        could_win = False
        #Colour all possible moving coordinates in a different colour.
        for coord in self._coords:
            coord.get_button().config(bg=colours.MOVE_SELECT_COLOUR)
            #Check the coordinate for any full towers.
            if coord.get_tower() and len(coord.get_tower().get_block_list()) == 3:
                could_win = True
        self._display_hint(could_win)
        return super()._choose_coord()  
    
    """
    _display_hint() picks the best hint/warning to display to the player and
    displays it using the message created earlier.
    """
    def _display_hint(self, could_win):
        #Warn the player if they have only one or two possible positions to move their Worker.
        if len(self._coords) <= 2:
            self._msg_hint.configure(text = "Warning! If both your Workers have no possible moves, you will lose!")
        elif could_win: #The Worker has a full tower adjacent to them
            self._msg_hint.configure(text = "Hint: Scale a tower three stories high to win!")
        else: #Remind the player what movements can occur
            self._msg_hint.configure(text = "Hint: You can move\n\t\u2022On the same level\n\t\u2022Up one level, or\n\t\u2022Down any number of levels!")
    
    """
    _check_extra_moves() is implemented in this class to revert the colours of
    the coordinates' backgrounds to what they were originally. It also wipes
    the message to be blank again, ready to display the next hint.
    """
    def _check_extra_moves(self, selected_worker):
        for coord in self._coords:
            #Reset the background colours
            if coord.get_tower():
                height = len(coord.get_tower().get_block_list())
                coord.get_button().config(bg=colours.BLOCK_COLOURS[height])
            else:
                coord.get_button().config(bg=colours.EMPTY_SQUARE_COLOUR)
        #Destroy the message containing hints.
        self._msg_hint.destroy()
    
    """
    _extra_check_neighbours() wipes the hint from the message, as the player
    will have already made their move.
    """
    def _extra_check_neighbours(self, neighbours):
        pass

    """
    _check_invalid() is an overridden method from the parent MoveAction class.
    It destroys the hint message before returning the normal method. This
    means the hints don't layer on top of each other in the UI.
    """
    def _check_invalid(self, movable_coordinates, new_coordinate):
        #Destroy hint message
        self._msg_hint.destroy()
        return super()._check_invalid(movable_coordinates, new_coordinate)