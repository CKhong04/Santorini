"""
TutorialMoveAction contains the logic used when players are in Tutorial Mode.
It can highlight the possible movement squares and provide prompts to the user.

Created by: Carissa Khong, 33111065
Date last updated: 29/05/2025
"""

from .MoveAction import MoveAction
from Aesthetics import colours

class TutorialMoveAction(MoveAction):

    def __init__(self, window, label, game_board, wait_var, player):
        super().__init__(window, label, game_board, wait_var, player)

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
        #Colour all possible moving coordinates in a different colour.
        for coord in self._coords:
            coord.get_button().config(bg=colours.SELECTABLE_COLOUR)
        return super()._choose_coord()
        
    
    """
    _check_extra_moves() is implemented in this class to revert the colours of
    the coordinates' backgrounds to what they were originally.
    """
    def _check_extra_moves(self, selected_worker):
        for coord in self._coords:
            #Reset the background colours
            if coord.get_tower():
                height = len(coord.get_tower().get_block_list())
                coord.get_button().config(bg=colours.BLOCK_COLOURS[height])
            else:
                coord.get_button().config(bg=colours.EMPTY_SQUARE_COLOUR)
    
    """For this class, there is no need for extra checks on neighbours."""
    def _extra_check_neighbours(self, neighbours):
        pass