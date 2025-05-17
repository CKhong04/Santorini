"""
ArtemisMoveAction governs Artemis' movement that occurs when the player
equipped with Artemis moves, including logic for when they take the additional
move and when they do not.

Created by: Carissa Khong, 33111065
Date last updated: 17/05/2025
"""

from tkinter import messagebox
from .MoveAction import MoveAction

class ArtemisMoveAction(MoveAction):
    def __init__(self, window, label, game_board, wait_var, player):
        super().__init__(window, label, game_board, wait_var, player)
        self._move_count = 1
        self._old_coord = None
    
    """
    action() extends from MoveAction's action method. The player is prompted
    about whether they want a second move action. If they do, their initial
    position is saved to remove it as a move option.
    """
    def action(self, selected_worker = None):
        if selected_worker is not None:
            self._selected_worker = selected_worker
        else: #Save the initial position on the first move.
            self._old_coord = self._game_board.get_selected_coordinate()
        move = super().action()
        if move is None:
            #Movement failed, return immediately
            return
        elif self._move_count == 1:
            #Check if the player wants to use their power.
            use_power = messagebox.askyesno(title=f"Use God Card: \n", message=f"Would you like to use your god card, Artemis' power on this turn?")
            #Create an extra move if the player wants to move again.
            if use_power:
                self._move_count += 1
                while True:
                    new_move = self.action(move)
                    #Where movement failed, reset move count.
                    if new_move is not None:
                        move = new_move
                        break
        return move
    
    """
    validation() takes the super method. If this is the second move action for
    the turn, the original coordinate is removed as a move option so the player
    cannot move back there. The list is then returned.
    """
    def validation(self, coord = None):
        neighbours = super().validation(coord)
        if self._move_count == 2:
            #If on the second turn, try to remove the initial coordinate.
            try:
                neighbours.remove(self._old_coord)
            #If a ValueError comes up, the coordinate cannot be found, ignore.
            except ValueError:
                pass
        return neighbours
    