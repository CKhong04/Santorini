"""
A class to represent the Coordinates used within the Santorini Game.
Each coordinate represents a spot on the Game Board.
The Coordinate class keeps track of its own location and whether it has a
worker or tower on top of it.

Created by: Carissa Khong, 33111065
Date last updated: 26/04/2025

"""

import Tower as tow
import tkinter as tk


class Coordinate:
    def __init__(self, i, j, button: tk.Button):
        self.__row = i
        self.__column = j
        self.__worker_occupied = False
        self.__tower_occupied = False
        self.__tower = None
        self.__button = button

    """
    get_worker_occupied returns True where there is a worker and False where
    there is no worker on the Coordinate.
    """
    def get_worker_occupied(self):
        return self.__worker_occupied

    """set_worker_occupied() sets the value of __worker_occupied."""
    def set_worker_occupied(self, val: bool):
        self.__worker_occupied = val

    """get_coordinate() returns the location of the Coordinate."""
    def get_coordinate(self):
        return (self.__row, self.__column)

    """get_tower_occupied() returns whether a Tower occupies the Coordinate."""
    def get_tower_occupied(self):
        return self.__tower_occupied

    """
    set_tower_occupied() sets the value of __tower_occupied, as well as the
      __tower attribute.
    """
    def set_tower_occupied(self, val: bool, tower: tow = None):
        if val:
            self.__tower_occupied = val
            self.__tower = tower

    """get_tower() returns the tower located on the Coordinate."""
    def get_tower(self):
        return self.__tower
    
    """get_button() returns its associated button."""
    def get_button(self):
        return self.__button