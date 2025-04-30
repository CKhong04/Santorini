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

class Worker:

    def __init__(self, window, coordinate: Coordinate, canvas: tk.Canvas, shape):
        self.__coord = coordinate
        self.__shape = shape
        self.window = window
        self.__canvas = canvas

        self.place_worker()

    def place_worker(self):
        shape = ps.PlayerShape(self.window, self.__shape, self.__canvas)
        shape.create_shape(self.__canvas)
        self.__coord.set_worker_occupied(True)
    
    def valid_move(self):
        pass

    def __valid_build(self):
        # coordinate occupied by worker
        # coordinate more than one block away
        valid_build_list = []
        
        row, col = self.__cord.get_coordinate()
        
        # # tower has three levels and dome
        # if self.__coord.get_tower_occupied() == True:
        #     self.__coord.get_tower().get_has_dome == True
        

        # Loop through all the surrounding grid centered around the current position
        for i in [-1, 1]: 
            for j in [-1, 1]:

                check_row, check_col = row + i, col + j

                # check the new coordinates are within bounds of the game board
                # how to access game board coords?
                if 0 <= check_row < len(game_board) and 0 <= check_col < len(game_board[0]):
                    neighbor = game_board[check_row][check_col]  # Get the neighboring coordinate

                    # Check if the coordinate is unoccupied by a worker and not blocked by a tower
                    # how to check if has dome
                    if neighbor.get_worker_occupied() == False and neighbor.get_tower_occupied() == False and neighbor.get_tower().get_has_dome() == True:
                        valid_build_list.append((check_row, check_col))
    
    def get_coordinate(self):
        return self.__coord
    
    def set_coordinate(self, coordinate: Coordinate):
        self.__coord = coordinate