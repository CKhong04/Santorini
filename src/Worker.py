"""
The Worker class represents a worker, which belongs to a player. It is the
object a player can move on the board. This class contains methods for the
workers to use, such as checking its own valid moves and valid build squares
and being able to set and get its coordinate position.

Created by: Carissa Khong, 33111065
Date last updated: 3/05/2025
Updated by: Chaitsee Mankad, 33110301, De-arne Baker, 33106797
"""

import tkinter as tk
import Coordinate
import Aesthetics.PlayerShape as ps
import Aesthetics.colours as c

class Worker:

    def __init__(self, window, coordinate: Coordinate, canvas: tk.Canvas, shape):
        self._coord = coordinate
        self._coord.set_canvas(canvas)
        self._shape = shape
        self.window = window
        self._valid_moves = None
        self._valid_builds = None

        self.canvas = canvas

        self._place_worker()

    """
    _place_worker() is a private method that calls the create_shape method of
    the PlayerShape class, setting the coordinate to say it has a worker on it.
    """
    
    def remove_worker(self, old_coordinate):
        # remove worker from old coordinate
        old_coordinate.set_worker_occupied(False)
        old_coordinate.set_canvas(None)

    
    def _place_worker(self):
        shape = ps.PlayerShape(self.window, self._shape, self._coord.get_canvas())
        shape.create_shape(self._coord.get_canvas())
        self._coord.set_worker_occupied(True)


    """
    get_coordinate() returns the coordinate where the worker is currently on.
    """
    def get_coordinate(self):
        return self._coord
    
    """set_coordinate() sets the workers coordinate to the given value."""
    def set_coordinate(self, coordinate: Coordinate):
        self._coord = coordinate
        self.canvas = tk.Canvas(coordinate.get_button(), width = 40, height = 43, bg=c.EMPTY_SQUARE_COLOUR, highlightthickness=0)
        self._coord.set_canvas(self.canvas)
        self._place_worker()

    """get_valid_moves() returns the list of valid moves for the worker."""
    def get_valid_moves(self):
        if self._valid_moves is None:
            return [1,2]
        else:
            return self._valid_moves

    """set_valid_moves() changes the list of valid moves to the input."""
    def set_valid_moves(self, moves: list):
        self._valid_moves = moves
    
    """get_valid_builds() returns the list of valid builds for the worker."""
    def get_valid_builds(self):
        if self._valid_builds is None:
            return [1,2]
        else:
            return self._valid_builds
    """set_valid_builds() changes the list of valid builds to the input."""
    def set_valid_builds(self, builds: list):
        self._valid_builds = builds