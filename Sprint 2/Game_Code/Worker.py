"""
The Worker class represents a worker, which belongs to a player. It is the
object a player can move on the board. This class contains methods for the
workers to use, such as checking its own valid moves and valid build squares
and being able to set and get its coordinate position.

Created by: Carissa Khong, 33111065
Date last updated: 27/04/2025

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

    def __valid_build():
        pass
    
    def get_coordinate(self):
        return self.__coord
    
    def set_coordinate(self, coordinate: Coordinate):
        self.__coord = coordinate