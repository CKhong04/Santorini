"""
<<Class description>>

Created by: Chaitsee Mankad, 33110301
Updated by: De-arne Baker, 33106797 and Carissa Khong, 33111065
Date last updated: 03/05/2025

"""

import tkinter as tk
from tkinter import messagebox

from Conditions import LoseCondition as lc

from Behaviour import Build as b 

class Turn:
    
    def __init__(self, window, player, game_board, wait_var: tk.IntVar):
        
        self._valid_coordinates = [] # ahhh is this for which it can be built or moved to???
        self._selected_coordinate = None # type Coordinate
        self._selected_worker = None
        self._curr_coordinate = None
        self._player = player
        self._window = window
        self._game_board = game_board
        self._power_status = False
        self._waiting = wait_var

    def _check_power(self, player):
        self.power_status = messagebox.askyesno(title=f"Use Player {player+1}'s God Card: \n", message=f"Would you like to use your god card {self._players[player].get_god_card().god_name} power on this turn? ")
        return self.power_status

    def select_worker(self):
        self._selected_worker = None
        
        # check if the coordinate has a worker on it
        if not self._curr_coordinate.get_worker_occupied():
            messagebox.showinfo("No worker selected", "Please select a worker to move")
            return
       
        for worker in self._player.get_workers():
            if worker.get_coordinate() == self._curr_coordinate:
                self._selected_worker = worker
        if self._selected_worker is None:
            messagebox.showinfo("Select own worker", "Please select your own worker to move.")

    
    def move(self,label):
        # check if the players workers can move (ie. lose condition)
        game_lost = lc.LoseCondition(self._player.get_player_num())
        
        # game lost - no valid moves
        if game_lost == self._player.get_player_num():
            messagebox.showinfo(f"Player {self._player.get_player_num() + 1} Loses!", f"Player {self._player.get_player_num()+1} has lost the game!")
            return (self._player.get_player_num(), "Lose")

        # game continues
        else:
            # select worker to move
            label.configure(text="Please choose a worker to move")
            
            self._window.wait_variable(self._waiting) # wait until worker is selected

            self._curr_coordinate = self._game_board.get_selected_coordinate()
            self.select_worker()

            if self._selected_worker is not None:
            
                # select coordinate to move to
                label.configure(text="Please choose a coordinate to move to")
                
                self._window.wait_variable(self._waiting)

                movable_coordinates = self.get_valid_moves()
                new_coordinate = self._game_board.get_selected_coordinate()

            
                # no valid moves 
                if movable_coordinates is None:
                    messagebox.showinfo("No valid moves", "This worker has no valid moves")
                    return
                # chick invalid move
                elif new_coordinate not in movable_coordinates:
                    messagebox.showinfo("Invalid move", "Please select a valid coordinate to move to")
                    return
                # valid moves
                else:
                    # for now ignoring god cards 

                    # select valid coordinate to move to
                    if new_coordinate in movable_coordinates:   # don't really need this check
                        
                        # remove worker off current coordinate
                        self._selected_worker.remove_worker(self._selected_worker.get_coordinate())

                        # set selected coordinate to the new coordinate
                        self._selected_worker.set_coordinate(new_coordinate)
                        #self._selected_worker._place_worker()

                        return self._game_board.get_selected_coordinate()


    
    def build(self):
        # call build class
        b.Build(self._selected_coordinate, self._player, self._game_board)
        # check if god card activated 
        if self._power_status == False:
            b.Build(self._selected_coordinate, self._player, self._game_board)
        # call win condition after moving

        # win_cond = wc.WinCondition(self._player.get_number()).check_win()
        # lose_cond = lc.LoseCondition(self._player.get_number()).check_lose()
        # if win_cond != False and lose_cond != False:
        #     messagebox.showinfo(title=f"Player {win_cond} Wins!", message=f"Player {win_cond} Wins!")

    def get_valid_moves(self):
        neighbours = self._curr_coordinate.get_neighbours(self._game_board.get_all_coordinates())
        temp = []
        for i in range(len(neighbours)):
            nb = neighbours[i]
            #If a worker is already on the coordinate, cannot move there
            if nb.get_worker_occupied():
                continue
            #Both the neighbour and current coordinate have towers on them
            elif nb.get_tower_occupied() and self._curr_coordinate.get_tower_occupied():
                #Check if the neighbouring tower is two or more levels above the current.
                    if len(nb.get_tower().get_block_list()) > len(self._curr_coordinate.get_tower().get_block_list + 1):
                        continue
            #Only the neighbouring coordinate has a tower
            elif nb.get_tower_occupied():
                if len(nb.get_tower().get_block_list()) >= 2:
                    continue
            #Everything else can be appended
            else:
                temp.append(nb)
        self._selected_worker.set_valid_moves(temp)
        return temp
    
 
    def get_valid_build(self):
        # coordinate occupied by worker
        # coordinate more than one block away
        valid_build_list = []
        
        row, col = self._curr_coordinate.get_coordinate()
        
        # # tower has three levels and dome
        # if self._coord.get_tower_occupied() == True:
        #     self._coord.get_tower().get_has_dome == True

        # Loop through all the surrounding grid centered around the current position
        for i in [-1,0, 1]: 
            for j in [-1,0, 1]:
                if i == 0 and j == 0:
                    continue  # Skip current tile

                check_row, check_col = row + i, col + j

                # check the new coordinates are within bounds of the game board
                # how to access game board coords?
                if 0 <= check_row < self._game_board.board_size and 0 <= check_col < self._game_board.board_size:
                    neighbor = self._game_board.get_coordinate(check_row, check_col)  # Get the neighboring coordinate

                    # Check if the coordinate is unoccupied by a worker and not blocked by a domed tower
                    if neighbor.get_worker_occupied() == False and neighbor.get_tower_occupied() == False:
                        valid_build_list.append((check_row, check_col))
                    elif neighbor.get_worker_occupied() == False and neighbor.get_tower_occupied() == True:
                        if len(neighbor.get_tower().get_block_list()) <= 3 and neighbor.get_tower().get_has_dome() == False:
                            valid_build_list.append((check_row, check_col))       
        return valid_build_list                 