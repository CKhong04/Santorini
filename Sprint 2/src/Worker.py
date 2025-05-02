"""
The Worker class represents a worker, which belongs to a player. It is the
object a player can move on the board. This class contains methods for the
workers to use, such as checking its own valid moves and valid build squares
and being able to set and get its coordinate position.

Created by: Carissa Khong, 33111065
Date last updated: 30/04/2025
Updated by: Chaitsee Mankad, 33110301
"""

import tkinter as tk
from tkinter import messagebox
import Coordinate
import PlayerShape as ps
import GameBoard

class Worker:

    def __init__(self, window, coordinate: Coordinate, canvas: tk.Canvas, shape, board: GameBoard):
        self._coord = coordinate
        self._coord.set_canvas(canvas)
        self._shape = shape
        self.window = window
        self._valid_moves = []
        self._valid_builds = []

        self._place_worker()

    """
    _place_worker() is a private method that calls the create_shape method of
    the PlayerShape class, setting the coordinate to say it has a worker on it.
    """
    
    def remove_worker(self, old_coordinate):
        # remove worker from old coordinate
        old_coordinate.set_worker_occupied(False)
        old_coordinate._canvas.delete()

    
    def _place_worker(self):
        shape = ps.PlayerShape(self.window, self._shape, self._coord.get_canvas())
        shape.create_shape(self._coord.get_canvas())
        self._coord.set_worker_occupied(True)
    
    def valid_move(self):
        valid_move_list = []

        for i in [-1,1]:
            for j in [-1,1]:
                check_row, check_col = self._coord.get_coordinate()[0] + i, self._coord.get_coordinate()[1] + j

                # check the new coordinates are within bounds of the game board
                if 0 <= check_row < len(game_board) and 0 <= check_col < len(game_board[0]):
                    neighbor = game_board[check_row][check_col]

                    if neighbor.get_worker_occupied() == False:
                        # Check if the tower height is less than or equal to the current worker's tower height + 1
                        if neighbor.get_tower().get_height() <= self._coord.get_tower().get_height() + 1:
                            valid_move_list.append((check_row, check_col))

        return valid_move_list


    def _valid_build(self, game_board):
        # coordinate occupied by worker
        # coordinate more than one block away
        valid_build_list = []
        
        row, col = self._cord.get_coordinate()
        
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
                if 0 <= check_row < self._board.board_size and 0 <= check_col < self._board.board_size:
                    neighbor = self._board.get_coordinate(check_row, check_col)  # Get the neighboring coordinate

                    # Check if the coordinate is unoccupied by a worker and not blocked by a domed tower
                    if neighbor.get_worker_occupied() == False and neighbor.get_tower_occupied() == False:
                        valid_build_list.append((check_row, check_col))
                    elif neighbor.get_worker_occupied() == False and neighbor.get_tower_occupied() == True:
                        if len(neighbor.get_tower().get_block_list()) <= 3 and neighbor.get_tower().get_has_dome() == False:
                            valid_build_list.append((check_row, check_col))       
        return valid_build_list                 
    
    """
    get_coordinate() returns the coordinate where the worker is currently on.
    """
    def get_coordinate(self):
        return self._coord
    
    """set_coordinate() sets the workers coordinate to the given value."""
    def set_coordinate(self, coordinate: Coordinate):
        self._coord = coordinate

    """get_valid_moves() returns the list of valid moves for the worker."""
    def get_valid_moves(self):
        return self._valid_moves

    """set_valid_moves() changes the list of valid moves to the input."""
    def set_valid_moves(self, moves: list):
        self._valid_moves = moves
    
    """get_valid_builds() returns the list of valid builds for the worker."""
    def get_valid_builds(self):
        return self._valid_builds

    """set_valid_builds() changes the list of valid builds to the input."""
    def set_valid_builds(self, builds: list):
        self._valid_builds = builds