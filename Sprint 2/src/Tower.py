"""
<<Class description>>

Created by: Chaitsee Mankad, 3110301
Date last updated: 30/04/2025

"""

import tkinter as tk
from tkinter import messagebox

import Coordinate

class Tower:
    
    def __init__(self, window, coordinate: Coordinate, canvas: tk.Canvas, shape):
        self._coord = coordinate
        self._shape = shape
        self.window = window
        self._canvas = canvas

        self._block_list = []
        self._has_dome = bool

    def get_block_list(self):
        return self._block_list
    
    def get_has_dome(self):
        return self._has_dome
    
    def set_has_dome(self, dome_bool: bool):
        self._has_dome = dome_bool