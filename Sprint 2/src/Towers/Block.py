"""
Block is class the represents the blocks that are built by workers during turns. 
Blocks can be built on top of one another so the block level is also passed in 
so that it knows where in the tower it is, with a getter method to return it.

Created by: Chaitsee Mankad, 33110301
Updated by: 
Date last updated: 30/04/2025

"""

import tkinter as tk
from tkinter import messagebox

import Coordinate

class Block:

    def __init__(self, coordinate: Coordinate, block_level: int):
        self._coord = coordinate
        # self._shape = shape
        # self.window = window
        # self._canvas = canvas

        self._block_level = block_level

    """
    get_block_level() is a method that returns an integer which is the level in the tower that the block is.
    """
    def get_block_level(self):
        return self._block_level