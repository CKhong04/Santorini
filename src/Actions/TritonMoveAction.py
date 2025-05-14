"""
Class documentation

Created by: Carissa Khong, 33111065
Last updated: 14/05/2025
"""

from tkinter import messagebox
from .MoveAction import MoveAction

class TritonMoveAction(MoveAction):
    def __init__(self, window, label, game_board, wait_var, player):
        super().__init__(window, label, game_board, wait_var, player)
        self._extra_move = False
        self._can_ask = False

    def action(self):
        action = super().action()
        if type(action) is tuple:
            return action
        #Now check the neighbours of the selected coordinate.
        self._can_ask = True
        self.validation(self._game_board.get_selected_coordinate())
        #Check if the flag is True, if it is, call another action.
        if self._extra_move:
            #Reset the extra move for the next turn
            self._extra_move = False
            #Make the player pick their worker again.
            self._choose_worker()
            #Repeat the move action.
            self.action()
        return action
    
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
                    self._first_ask = False
        temp = []
        for i in range(len(neighbours)):
            nb = neighbours[i]
            #If a worker is already on the coordinate, cannot move there
            if nb.get_worker_occupied():
                continue
            #Both the neighbour and current coordinate have towers on them
            elif nb.get_tower_occupied() and self._curr_coordinate.get_tower_occupied():
                #Check if the neighbouring tower is two or more levels above the current.
                if len(nb.get_tower().get_block_list()) > len(self._curr_coordinate.get_tower().get_block_list()) + 1:
                    continue
            #Only the neighbouring coordinate has a tower
            elif nb.get_tower_occupied():
                if len(nb.get_tower().get_block_list()) >= 2:
                    continue
            #Everything else can be appended
            temp.append(nb)
        return temp
    
    def _choose_worker(self):
        return super()._choose_worker()