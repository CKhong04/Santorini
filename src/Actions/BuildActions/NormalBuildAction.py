"""
NormalBuildAction is used by any players who are not equipped with a god card
which has a power related to the building phase of the turn. It implements the
abstract methods in its parent class.

Created by: Carissa Khong, 33111065
Date last updated: 22/05/2025
"""

from .BuildAction import BuildAction

class NormalBuildAction(BuildAction):
    def __init__(self, window, label, game_board, selected_worker, wait_var):
        super().__init__(window, label, game_board, selected_worker, wait_var)

    """_check_god_card() is a blank method, with logic to be implemented."""
    def _check_god_card(self):
        pass

    """
    _check_extra_build() does not need to vary the neighbours list, therefore
    it returns the list, unaltered.
    """
    def _check_extra_build(self, neighbours):
        return neighbours