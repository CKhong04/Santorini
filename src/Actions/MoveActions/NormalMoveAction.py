"""
NormalMoveAction implements some of the abstract methods as detailed in the
abstract MoveAction class from which it extends. NormalMoveAction is the
movement action taken by any players who do not have a god card action that
affects movement.

Created by: Carissa Khong, 33111065
Date last updated: 21/05/2025
"""

from .MoveAction import MoveAction

class NormalMoveAction(MoveAction):
    def __init__(self, window, label, game_board, wait_var, player):
        super().__init__(window, label, game_board, wait_var, player)

    """
    _worker_check() in NormalMoveAction can only ever call the _select_worker
    method. Therefore, it ignores the second passed in variable.
    """
    def _worker_check(self, selected_worker = None):
        self._select_worker()

    """
    NormalMoveAction does not need to check for extra moves. _check_extra_moves
    is therefore an empty method, which just passes.
    """
    def _check_extra_moves(self, list_coord):
        pass

    """NormalMoveAction has no need for extra checks on neighbours."""
    def _extra_check_neighbours(self, neighbours):
        pass
