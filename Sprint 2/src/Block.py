"""
Block is class the represents the blocks that are built by workers during turns

Created by: Chaitsee Mankad, 33110301
Updated by: 
Date last updated: 30/04/2025

"""

import tkinter as tk
from tkinter import messagebox

import Coordinate

class Block:

    def __init__(self, window, coordinate: Coordinate, block_level: int, canvas: tk.Canvas, shape):
        self._coord = coordinate
        self._shape = shape
        self.window = window
        self._canvas = canvas

        self._block_level = block_level

    def get_block_level(self):
        return self._block_level