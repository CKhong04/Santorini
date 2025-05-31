"""
MoveAction is an abstract class that inherits from the abstract Action class.
MoveAction implements parts of the methods, leaving other parts abstract for
any inheriting classes to implement themselves.

Created by: De-arne Baker, 33106797
Updated by: Carissa Khong, 33111065
Date last updated: 31/05/2025
"""

from abc import ABC, abstractmethod
import tkinter as tk
from tkinter import messagebox
from ..Action import Action
from Conditions import LoseCondition as lc, WinCondition as wc

class MoveAction(Action, ABC):
    def __init__(self, window, label, game_board, wait_var: tk.IntVar, player):
        self._window = window
        self._label = label
        self._game_board = game_board
        self._waiting = wait_var
        self._selected_worker = None
        self._player = player

    """
    _select_worker() checks if the button the player has chosen contains a
    worker. If it does, it checks which worker has been chosen. Where the
    worker chosen is from the correct player, the variable is set to this
    worker. Otherwise, the player is prompted to choose again.
    """
    def _select_worker(self):
        self._label.configure(text="Please choose a worker to move.")
        self._window.wait_variable(self._waiting)
        self._curr_coordinate = self._game_board.get_selected_coordinate()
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

    @abstractmethod
    def _worker_check(self, selected_worker):
        pass
    
    """
    action() defines the skeleton of the algorithm for movement. The individual
    methods called within action may be changed within the concrete subclasses.
    """
    def action(self, selected_worker = None):
        self._worker_check(selected_worker)

        if self._selected_worker is not None:
            (list_coord, new_coord) = self._choose_coord()
            #Check if the player has lost the game
            lose = self._check_lose()
            if lose is not None:
                return lose
            invalid = self._check_invalid(list_coord, new_coord)
            if invalid:
                return
            else:
                selec_worker = self._move_is_valid(new_coord)
                new_win = self._check_extra_moves(selec_worker)
                #Player has won when executing the above method
                if new_win is not None:
                    return new_win
                return selec_worker   
    
    """
    _move_is_valid() is a private helper method for action() which handles
    the logic for a valid move.
    """
    def _move_is_valid(self, new_coordinate):
        #Remove worker off current coordinate
        self._selected_worker.remove_worker(self._selected_worker.get_coordinate())

        #Set selected coordinate to the new coordinate
        self._selected_worker.set_coordinate(new_coordinate)
        self._selected_worker._place_worker()

        #Check if the self._player is now in a winning position
        win = self._check_win()
        if win is not None:
            return win

        #Set the valid moves for the worker according to its new position.
        self._selected_worker.set_valid_moves(self.validation(new_coordinate))
        return self._selected_worker
    
    """_choose_coord() is used for players to pick a coordinate to move to."""
    def _choose_coord(self):
        # select coordinate to move to
        self._label.configure(text="Please choose a coordinate to move to")
        self._window.wait_variable(self._waiting)

        movable_coordinates = self.validation()
        new_coordinate = self._game_board.get_selected_coordinate()
        return (movable_coordinates, new_coordinate)

    """_check_lose() is a private method which checks if a player has lost."""
    def _check_lose(self):
        game_lost = lc.LoseCondition(self._player.get_player_num()).check_lose(self._player.get_workers())
        if game_lost == self._player.get_player_num():
            messagebox.showinfo(f"Player {self._player.get_player_num() + 1} Loses!", f"Player {self._player.get_player_num()+1} has lost the game!")
            return (self._player.get_player_num(), "Lose")
    
    """
    _check_invalid() checks if the movement has been invalid, returning True if
    it is invalid. If it is valid, it returns False.
    """
    def _check_invalid(self, movable_coordinates, new_coordinate):
        # no valid moves 
        if len(movable_coordinates) == 0:
            self._selected_worker.set_valid_moves([])
            messagebox.showinfo("No valid moves", "This worker has no valid moves")
            return True
        # check invalid move
        elif new_coordinate not in movable_coordinates:
            messagebox.showinfo("Invalid move", "Please select a different coordinate to move to")
            return True
        return False
    
    """_check_win() is a private method for checking if a player has won."""
    def _check_win(self):
        game_won = wc.WinCondition(self._player.get_player_num()).check_win(self._selected_worker)
        if game_won == self._player.get_player_num():
            return (self._player.get_player_num(), "Win!")
    
    @abstractmethod
    def _check_extra_moves(self, selected_worker):
        pass
    
    """
    validation() is a skeleton method, calling several other methods, obtaining
    all neighbours of the coordinate. Then, all are checked to see if they are
    valid places the worker could move to, through a call to the helper method.
    """
    def validation(self, coord = None):
        if coord is None:
            neighbours = self._curr_coordinate.get_neighbours(self._game_board.get_all_coordinates())
        else:
            neighbours = coord.get_neighbours(self._game_board.get_all_coordinates())
            extra_res = self._extra_check_neighbours(neighbours)
            if extra_res is not None:
                neighbours = extra_res
        return self._check_neighbours(neighbours)
    
    @abstractmethod
    def _extra_check_neighbours(self, neighbours):
        pass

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