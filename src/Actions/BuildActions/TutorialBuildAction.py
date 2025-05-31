"""
TutorialBuildAction shows visual aides for the player, allowing them to see
which coordinates are possible for them to build on in any particular turn.
It extends from the BuildAction class and makes the appropriate changes to the
methods which are abstract in the parent class.

Created by: Carissa Khong, 33111065
Date last updated: 31/05/2025
"""

import tkinter as tk

from .BuildAction import BuildAction
from Aesthetics import colours

class TutorialBuildAction(BuildAction):

    def __init__(self, window, label, game_board, wait_var, player):
        super().__init__(window, label, game_board, wait_var, player)
        #Create a message to display hints.
        size = window.getvar("board_size")
        self._msg_hint = tk.Message(window, text = "", font = colours.HINT_FONT, width = 300)
        self._msg_hint.grid(row = size + 8, column = 0, columnspan = size)
        #Colour all possible build coordinates a different colour.
        self._coords = self.validation()
        for coord in self._coords:
            coord.get_button().config(bg=colours.BUILD_SELECT_COLOUR)
        self._msg_hint.configure(text = "Hint: You can build on any coordinate except\n\t\u2022If it is occupied by a Worker\n\t\u2022If it already has a Dome (blue circle)")

    """_check_extra_build() is unnecessary here, therefore return."""
    def _check_extra_build(self, neighbours):
        return neighbours

    """
    _check_god_card() is used to revert coordinates to their appropriate
    colours, as that is the special function of this class, not relatd to a god
    power.
    """
    def _check_god_card(self):
        for coord in self._coords:
            #Reset the background colours
            if coord.get_tower_occupied():
                height = len(coord.get_tower().get_block_list())
                coord.get_button().config(bg=colours.BLOCK_COLOURS[height])
            else:
                coord.get_button().config(bg=colours.EMPTY_SQUARE_COLOUR)
        #Destroy the message which contains the hint.
        self._msg_hint.destroy()
    
    """
    _check_selected() is an overwritten method from the BuildAction parent
    class. If the super method returns False, the build was invalid. In this
    case, the hint message should be destroyed to prevent layering of messages
    in the UI.
    """
    def _check_selected(self, list, coord):
        result = super()._check_selected(list, coord)
        if not result:
            self._msg_hint.destroy()
        return result