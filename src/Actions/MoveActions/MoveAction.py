"""
Move is a concrete class that implements the abstract Action class which checks
checks valid moves and allows the player to move their worker.

Created by: De-arne Baker, 33106797
Updated by: Carissa Khong, 33111065
Date last updated: 17/05/2025

"""

import tkinter as tk
from tkinter import messagebox
from ..Action import Action
from Conditions import LoseCondition as lc
from Conditions import WinCondition as wc

class MoveAction(Action):
    def __init__(self, window, label, game_board, wait_var: tk.IntVar, player):
        self._window = window
        self._label = label
        self._game_board = game_board
        self._waiting = wait_var
        self._selected_worker = None
        self._player = player

        self._label.configure(text="Please choose a worker to move.")
        self._window.wait_variable(self._waiting)
        self._curr_coordinate = self._game_board.get_selected_coordinate()
        self._select_worker()

    """
    action() implements the abstract method and contains the functionality for the selected worker to move.
    """
    def action(self):
    
        if self._selected_worker is not None:
        
            # select coordinate to move to
            self._label.configure(text="Please choose a coordinate to move to")
            
            self._window.wait_variable(self._waiting)

            movable_coordinates = self.validation()
            new_coordinate = self._game_board.get_selected_coordinate()
            #Check if the player has lost the game
            lose = self._check_lose()
            if lose is not None:
                return lose
        
            # no valid moves 
            if len(movable_coordinates) == 0:
                self._selected_worker.set_valid_moves([])
                messagebox.showinfo("No valid moves", "This worker has no valid moves")
                return
            # check invalid move
            elif new_coordinate not in movable_coordinates:
                messagebox.showinfo("Invalid move", "Please select a different coordinate to move to")
                return
            elif new_coordinate == self._curr_coordinate:
                messagebox.showinfo("Invalid move", "Please select a valid coordinate you haven't been on this turn to move to")
                return
            # valid moves
            else:
                return self._action_is_valid(new_coordinate)

    """
    _action_is_valid() is a private helper method for action() which handles
    the logic for a valid move.
    """
    def _action_is_valid(self, new_coordinate):
        # remove worker off current coordinate
        self._selected_worker.remove_worker(self._selected_worker.get_coordinate())

        # set selected coordinate to the new coordinate
        self._selected_worker.set_coordinate(new_coordinate)
        self._selected_worker._place_worker()

        #Check if the self._player is now in a winning position
        win = self._check_win()
        if win is not None:
            return win

        #Set the valid moves for the worker according to its new position.
        self._selected_worker.set_valid_moves(self.validation(new_coordinate))
        return self._selected_worker
    
    """
    validation() implements the abstract method, obtaining all neighbours of
    the coordinate. Then, all are checked to see if they are valid places the
    worker could move to, through a call to the helper method.
    """
    def validation(self, coord = None):
        if coord is None:
            neighbours = self._curr_coordinate.get_neighbours(self._game_board.get_all_coordinates())
        else:
            neighbours = coord.get_neighbours(self._game_board.get_all_coordinates())
        return self._check_neighbours(neighbours)
    
    """
    _check_neighbours() is a private helper method for the validation method.
    It checks whether certain criteria are met, before returning all valid
    neighbour coordinates.
    """
    def _check_neighbours(self, neighbours):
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

    """
    _select_worker() checks if the button the player has chosen contains a
    worker. If it does, it checks which worker has been chosen. Where the
    worker chosen is from the correct player, the variable is set to this
    worker. Otherwise, the player is prompted to choose again.
    """
    def _select_worker(self):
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

    """_check_lose() is a private method which checks if a player has lost."""
    def _check_lose(self):
        game_lost = lc.LoseCondition(self._player.get_player_num()).check_lose(self._player.get_workers())
        if game_lost == self._player.get_player_num():
            messagebox.showinfo(f"Player {self._player.get_player_num() + 1} Loses!", f"Player {self._player.get_player_num()+1} has lost the game!")
            return (self._player.get_player_num(), "Lose")
    
    """_check_win() is a private method for checking if a player has won."""
    def _check_win(self):
        game_won = wc.WinCondition(self._player.get_player_num()).check_win(self._selected_worker)
        if game_won == self._player.get_player_num():
            return (self._player.get_player_num(), "Win!")