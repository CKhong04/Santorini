"""
ArtemisMoveAction governs Artemis' movement that occurs when the player
equipped with Artemis moves, including logic for when they take the additional
move and when they do not.

Created by: Carissa Khong, 33111065
Date last updated: 31/05/2025
"""

from tkinter import messagebox
from .MoveAction import MoveAction

class ArtemisMoveAction(MoveAction):
    def __init__(self, window, label, game_board, wait_var, player):
        super().__init__(window, label, game_board, wait_var, player)
        self._move_count = 1
        self._old_coord = None
    
    """
    _worker_check() performs different logic, dependent on whether a selected
    worker has been passed in or not. This allows the class to differentiate
    between the first and second calls to the method within the turn.
    """
    def _worker_check(self, selected_worker = None):
        if selected_worker is not None:
            self._selected_worker = selected_worker
        else: 
            self._select_worker()
            #Save the initial position on the first move.
            self._old_coord = self._game_board.get_selected_coordinate()
    
    """
    _check_extra_moves() checks whether the player would like to use a second
    turn when they have this action class.
    """
    def _check_extra_moves(self, selected_worker):
        if self._move_count == 1:
            #Check if the player wants to use their power.
            use_power = messagebox.askyesno(title=f"Use God Card: \n", message=f"Would you like to use your god card, Artemis' power on this turn?")
            #Create an extra move if the player wants to move again.
            if use_power:
                self._move_count += 1
                while True:
                    self._curr_coordinate = selected_worker.get_coordinate()
                    new_move = self.action(selected_worker)
                    #Where movement failed, reset move count.
                    if new_move is not None:
                        selected_worker = new_move
                        break
                #Check if a player has now won the game after their second turn.
                win = self._check_win()
                if win is not None:
                    return win

    """
    _extra_check_neighbours() implements the abstract method, removing the
    first coordinate the player was on, if this is the second move.
    """
    def _extra_check_neighbours(self, neighbours):
        if self._move_count == 2:
            #If on the second turn, try to remove the initial coordinate.
            try:
                neighbours.remove(self._old_coord)
            #If a ValueError comes up, the coordinate cannot be found, ignore.
            except ValueError:
                pass
        return neighbours