"""
TritonMoveAction is a specialised instance of the MoveAction class. It is only
used for players equipped with the Triton god card. It makes minimal changes to
the validation method from the MoveAction class. It also calls its own action
method whenever the worker has moved into a perimeter space and the player
indicates that they would like to use their god power.

Created by: Carissa Khong, 33111065
Last updated: 17/05/2025
"""

from tkinter import messagebox
from .MoveAction import MoveAction

class TritonMoveAction(MoveAction):
    def __init__(self, window, label, game_board, wait_var, player):
        super().__init__(window, label, game_board, wait_var, player)
        self._extra_move = False
        self._can_ask = False

    """
    The action() method from the MoveAction class, with an extra call to
    validate the coordinate the player is moving to. Therefore, if the
    coordinate is on the perimeter of the board, the player can move again.
    """
    def action(self, selected_worker = None):
        if selected_worker is not None:
            self._selected_worker = selected_worker
        move = super().action()
        #Check if movement worked, otherwise, return immediately.
        if move is None:
            return
        if type(move) is tuple:
            return move
        #Now check the neighbours of the selected coordinate.
        self._can_ask = True
        self.validation(self._game_board.get_selected_coordinate())
        #Check if the flag is True, if it is, call another action.
        if self._extra_move:
            #Reset the extra move for the next turn
            self._extra_move = False
            #Repeat the move action.
            self._curr_coordinate = self._selected_worker.get_coordinate()
            self.action(move)
        return move
    
    """
    validation() checks the original neighbours list generated for its length.
    If the length is less than or equal to 5, it is a perimeter space and the
    player should be asked if they want to use Triton's power. 
    """
    def validation(self, coord=None):
        if coord is None:
            neighbours = self._curr_coordinate.get_neighbours(self._game_board.get_all_coordinates())
        else:
            neighbours = coord.get_neighbours(self._game_board.get_all_coordinates())
            #Check if the coordinate is in a perimeter space by checking the number of neighbours.
            if len(neighbours) <=5:
                if self._can_ask:
                    #Check if the player wants to use their power.
                    if messagebox.askyesno(title=f"Use God Card", message=f"Would you like to use your god card, Triton's power on this turn?"):
                        self._extra_move = True
                    self._can_ask = False
        return self._check_neighbours(neighbours)