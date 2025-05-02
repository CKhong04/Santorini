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
import LoseCondition as lc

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
        for worker in self.player.get_workers():
            if worker.get_coordinate() == self.selected_coordinate:
                self.selected_worker = worker


    def select_coordinate(self):
        pass

    def move(self, label: tk.Label):
        game_lost = lc.LoseCondition(self.player.get_player_num())
        if game_lost == self.player.get_player_num():
            messagebox.showinfo(f"Player {self.player.get_player_num() + 1} Loses!", f"Player {self.player.get_player_num()+1} has lost the game!")
            return (self.player.get_player_num(), "Lose")

        else:
        #get worker and valid move coordinates
            label.configure(text="Select a worker to move.")
            self.selected_coordinate = self.player.get_workers()[0].get_coordinate() # debugging purposes
            
            self.select_worker()
            
            if self.selected_worker is None:
                #messagebox.showinfo("No worker selected", "Please select a worker to move")
                pass
            else:
                movable_coordinates = self.get_valid_moves()
            
                if movable_coordinates is None:
                   # messagebox.showinfo("No valid moves", "This worker has no valid moves")
                   pass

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
        # while self.selected_coordinate is not in self.get_valid_moves
            # select_coordinate()
        # else
            #

        pass

    def get_valid_moves(self):
        neighbours = self.selected_coordinate.get_neighbours(self.game_board.get_all_coordinates())
        for i in range(len(neighbours)):
            nb = neighbours[i]
            #If a worker is already on the coordinate, cannot move there
            if nb.get_worker_occupied():
                neighbours.pop(i)
            elif nb.get_tower_occupied():

                if len(nb.get_tower())== 1:
                    pass
        #Check if these coordinates already have a worker on them or a tower that's too tall.
    