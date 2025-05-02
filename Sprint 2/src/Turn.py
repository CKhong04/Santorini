"""
<<Class description>>

Created by: Chaitsee Mankad, 33110301
Updated by: De-arne Baker, 33106797 and Carissa Khong, 33111065
Date last updated: 02/05/2025

"""

import tkinter as tk
from tkinter import messagebox

import Coordinate
import Player as p
from Conditions import LoseCondition as lc

class Turn:
    
    def __init__(self, window, player, game_board):
        
        self.__valid_coordinates = [] # ahhh is this for which it can be built or moved to???
        self.selected_coordinate = None # type Coordinate
        self.selected_worker = None
        self.curr_coordinate = None
        self.player = player
        self.window = window
        self.game_board = game_board

    def select_worker(self):
        self.selected_worker = None
        if not self.curr_coordinate.get_worker_occupied():
            messagebox.showinfo("No worker selected", "Please select a worker to move")
            return
        for worker in self.player.get_workers():
            if worker.get_coordinate() == self.curr_coordinate:
                self.selected_worker = worker
        if self.selected_worker is None:
            messagebox.showinfo("Select own worker", "Please select your own worker to move.")

    def move(self):
        game_lost = lc.LoseCondition(self.player.get_player_num())
        if game_lost == self.player.get_player_num():
            messagebox.showinfo(f"Player {self.player.get_player_num() + 1} Loses!", f"Player {self.player.get_player_num()+1} has lost the game!")
            return (self.player.get_player_num(), "Lose")

        else:
            self.curr_coordinate = self.game_board.get_selected_coordinate()
        #get worker and valid move coordinates
            self.select_worker()

            if self.selected_worker is None:
                return
            
            movable_coordinates = self.get_valid_moves()
        
            if movable_coordinates is None:
                messagebox.showinfo("No valid moves", "This worker has no valid moves")

            else:
                
            # for now ignoring god cards 
            
                #print("Select a coordinate to move to")
                
                # check losing condition


                # select valid coordiante to move to
                new_coordinate = self.game_board.get_selected_coordinate()
                if new_coordinate in movable_coordinates:
                    
                    # remove worker off current coordinate
                    self.select_worker.remove_worker(self.worker.get_coordinate())

                    # set selected coordinate to the new coordinate
                    self.worker.set_coordinate(new_coordinate)
                    self.select_worker.place_worker(new_coordinate)

                    return self.game_board.get_selected_coordinate()


    
    def build(self):
        # call build class
        b.Build(self.selected_coordinate, self._player, self._board)
        # check if god card activated 
        if self._power_status == False:
            b.Build(self.selected_coordinate, self._player, self._board)
        # call win condition after moving

        # win_cond = wc.WinCondition(self._player.get_number()).check_win()
        # lose_cond = lc.LoseCondition(self._player.get_number()).check_lose()
        # if win_cond != False and lose_cond != False:
        #     messagebox.showinfo(title=f"Player {win_cond} Wins!", message=f"Player {win_cond} Wins!")

    def get_valid_moves(self):
        neighbours = self.curr_coordinate.get_neighbours(self.game_board.get_all_coordinates())
        for i in range(len(neighbours)):
            nb = neighbours[i]
            #If a worker is already on the coordinate, cannot move there
            if nb.get_worker_occupied():
                neighbours.pop(i)
            #Both the neighbour and current coordinate have towers on them
            elif nb.get_tower_occupied() and self.curr_coordinate.get_tower_occupied():
                #Check if the neighbouring tower is two or more levels above the current.
                    if len(nb.get_tower()) > len(self.curr_coordinate.get_tower() + 1):
                        neighbours.pop(i)
            #Only the neighbouring coordinate has a tower
            elif nb.get_tower_occupied():
                if len(nb.get_tower()) >= 2:
                    neighbours.pop(i)
        self.selected_worker.set_valid_moves(neighbours)
        return neighbours
    