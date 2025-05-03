"""
A class to represent the Coordinates used within the Santorini Game.
Each coordinate represents a spot on the Game Board.
The Coordinate class keeps track of its own location and whether it has a
worker or tower on top of it.

Created by: Carissa Khong, 33111065
Updated by: De-arne Baker, 33106797
Date last updated: 03/05/2025

"""

import Towers.Tower as tow
import tkinter as tk


class Coordinate:
    def __init__(self, i, j, button: tk.Button):
        self._row = i
        self._column = j
        self._worker_occupied = False
        self._tower_occupied = False
        self._tower = None
        self._button = button
        self._canvas = None

    """
    get_worker_occupied returns True where there is a worker and False where
    there is no worker on the Coordinate.
    """
    def get_worker_occupied(self):
        return self._worker_occupied

    """set_worker_occupied() sets the value of _worker_occupied."""
    def set_worker_occupied(self, val: bool):
        self._worker_occupied = val

    """get_coordinate() returns the location of the Coordinate."""
    def get_coordinate(self):
        return (self._row, self._column)

    """get_tower_occupied() returns whether a Tower occupies the Coordinate."""
    def get_tower_occupied(self):
        return self._tower_occupied

    """
    set_tower_occupied() sets the value of _tower_occupied, as well as the
      _tower attribute.
    """
    def set_tower_occupied(self, val: bool, tower: tow = None):
        if val:
            self._tower_occupied = val
            self._tower = tower

    """get_tower() returns the tower located on the Coordinate."""
    def get_tower(self):
        return self._tower
    
    """set_tower() sets the value of the tower in Coordinate to the passed in."""
    def set_tower(self, tower: tow):
        self._tower = tower
    
    """get_button() returns its associated button."""
    def get_button(self):
        return self._button
    
    """get_canvas() returns the canvas on the Coordinate."""
    def get_canvas(self):
        return self._canvas
    
    """set_canvas() sets the value of self._canvas to the supplied canvas."""
    def set_canvas(self, canvas):
        if canvas != None:
            self._canvas = canvas
        else:
            self._canvas.destroy()
    
    """
    The get_neighbours() function assumes a rectangular board is used,
    returning all of a given coordinates neighbours.
    """
    def get_neighbours(self, coordinates):
        max_x = len(coordinates)-1
        max_y = len(coordinates[0])-1
        neighbours = []
        for nx in range(self._row-1, self._row+2):
            for ny in range(self._column - 1, self._column + 2):
                if self._check_neighbour_conditions(nx, ny, max_x, max_y):
                    neighbours.append((coordinates[nx][ny]))
        return neighbours
    
    """
    _check_neighbour_conditions() is a helper function to get_neighbours, which
    checks five different conditions, only returning True where all are True.
    """
    def _check_neighbour_conditions(self, ny, nx, max_x, max_y):
        conditions = [
            0 <= nx <= max_x,
            0 <= ny <= max_y,
            self._row != nx or self._column != ny
        ]
        return all(conditions)