"""
A class that represents the Tower that a Worker builds during their Turn.
It manages a list of Blocks that the tower is made up of and Dome.

Created by: Chaitsee Mankad, 3110301
Date last updated: 03/05/2025

"""

import tkinter as tk
from tkinter import messagebox

import Coordinate

class Tower:
    
    def __init__(self):
        self._block_list = []
        self._has_dome = False

    """
    get_block_list() returns the list of Blocks that make up the tower   
    """
    def get_block_list(self):
        return self._block_list
    
    """
    get_has_dome() is a getter method that returns a boolean that represents if the tower has a dome or not   
    """
    def get_has_dome(self, dome):
        return self._has_dome
    
    """
    set_has_dome() is a setter method that allows for the private boolean attribute _has_dome to be modified   
    """
    def set_has_dome(self, dome_bool: bool):
        self._has_dome = dome_bool