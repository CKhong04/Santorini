"""
Move is an abstract class that implements the Behaviour class 
which allows checks valid moves and allows the player to move their worker.

Created by: De-arne Baker, 33106797
Updated by: Carissa Khong, 33111065
Date last updated: 03/05/2025

"""

import tkinter as tk
from tkinter import messagebox
from .Behaviour import Behaviour

class Move(Behaviour):
    def __init__(self, window, label, game_board, wait_var: tk.IntVar, selected_worker, curr_coordinate,previous_coord):
        self._window = window
        self._label = label
        self._game_board = game_board
        self._waiting = wait_var
        self._selected_worker = selected_worker
        self._curr_coordinate = curr_coordinate
        self._previous_coord = previous_coord

    """
    behaviour() implements the abstract method and contains the functionality for the selected worker to move.
    """
    def behaviour(self):
    
        if self._selected_worker is not None:
        
            # select coordinate to move to
            self._label.configure(text="Please choose a coordinate to move to")
            
            self._window.wait_variable(self._waiting)

            movable_coordinates = self.validation()
            new_coordinate = self._game_board.get_selected_coordinate()

        
            # no valid moves 
            if len(movable_coordinates) == 0:
                self._selected_worker.set_valid_moves([])
                messagebox.showinfo("No valid moves", "This worker has no valid moves")
                return
            # check invalid move
            elif new_coordinate not in movable_coordinates:
                messagebox.showinfo("Invalid move", "Please select a valid coordinate you haven't been on this turn to move to")
                return
            elif new_coordinate == self._previous_coord:
                messagebox.showinfo("Invalid move", "Please select a different coordinate to move to")
                return
            # valid moves
            else:
                # for now ignoring god cards 

                # remove worker off current coordinate
                self._selected_worker.remove_worker(self._selected_worker.get_coordinate())

                # set selected coordinate to the new coordinate
                self._selected_worker.set_coordinate(new_coordinate)
                self._selected_worker._place_worker()
                #Set the valid moves for the worker according to its new position.
                self._selected_worker.set_valid_moves(self.validation(new_coordinate))
                return self._game_board.get_selected_coordinate()

    """
    validation() implements the abstract method and returns the valid adjacent coordinates to move to.
    """
    def validation(self, coord = None):
        if coord is None:
            neighbours = self._curr_coordinate.get_neighbours(self._game_board.get_all_coordinates())
        else:
            neighbours = coord.get_neighbours(self._game_board.get_all_coordinates())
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
