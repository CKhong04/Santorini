"""
TritonMoveAction is a specialised instance of the MoveAction class. It is only
used for players equipped with the Triton god card. It makes minimal changes to
the validation method from the MoveAction class. It also calls its own action
method whenever the worker has moved into a perimeter space and the player
indicates that they would like to use their god power.

Created by: Carissa Khong, 33111065
Last updated: 31/05/2025
"""

from tkinter import messagebox
from .MoveAction import MoveAction

class TritonMoveAction(MoveAction):
    def __init__(self, window, label, game_board, wait_var, player):
        super().__init__(window, label, game_board, wait_var, player)
        self._extra_move = False
        self._can_ask = False

    """
    _worker_check() checks whether the second parameter is passed in, amending
    logic.
    """
    def _worker_check(self, selected_worker = None):
        if selected_worker is not None:
            self._selected_worker = selected_worker
        else:
            self._select_worker()
    
    """
    _check_extra_moves() allows for potentially infinite moves for the player.
    It checks if the coordinate is on the perimeter of the board, as the player
    can then move again if they wish.
    """
    def _check_extra_moves(self, selected_worker):
        #Check the neighbours of the selected coordinate.
        self._can_ask = True
        self.validation(self._game_board.get_selected_coordinate())
        #Check if the flag is True, if it is, call another action.
        if self._extra_move:
            #Reset the extra move for the next turn
            self._extra_move = False
            #Repeat the move action.
            self._curr_coordinate = self._selected_worker.get_coordinate()
            self.action(selected_worker)
            #Check if the player has now won the game.
            win = self._check_win()
            if win is not None:
                return win
    
    """
    _extra_check_neighbours() is implemented in TritonMoveAction, checking if
    the player has moved into a perimeter space. If this is True, the player is
    prompted about taking an extra move turn. Appropriate values are modified.
    """
    def _extra_check_neighbours(self, neighbours):
        #Check if the coordinate is in a perimeter space by checking the number of neighbours.
        if len(neighbours) <=5:
            if self._can_ask:
                #Check if the player wants to use their power.
                if messagebox.askyesno(title=f"Use God Card", message=f"Would you like to use your god card, Triton's power on this turn?"):
                    self._extra_move = True
                self._can_ask = False