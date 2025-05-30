"""
TutorialBuildAction shows visual aides for the player, allowing them to see
which coordinates are possible for them to build on in any particular turn.
It extends from the BuildAction class and makes the appropriate changes to the
methods which are abstract in the parent class.

Created by: Carissa Khong, 33111065
Date last updated: 29/05/2025
"""

from .BuildAction import BuildAction
from Aesthetics import colours

class TutorialBuildAction(BuildAction):

    def __init__(self, window, label, game_board, wait_var, player):
        super().__init__(window, label, game_board, wait_var, player)
        #Colour all possible build coordinates a different colour.
        self._coords = self.validation()
        for coord in self._coords:
            coord.get_button().config(bg=colours.SELECTABLE_COLOUR)
    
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
            if coord.get_tower():
                height = len(coord.get_tower().get_block_list())
                coord.get_button().config(bg=colours.BLOCK_COLOURS[height])
            else:
                coord.get_button().config(bg=colours.EMPTY_SQUARE_COLOUR)
        