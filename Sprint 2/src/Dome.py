"""
<<Class description>>

Created by: Chaitsee Mankad
Date last updated: 30/04/2025

"""

import tkinter as tk
from tkinter import messagebox

import Coordinate

class Dome:
    def __init__(self, coordinate: Coordinate, shape):
        self._coord = coordinate
        self._shape = shape
        # self.window = window
        # self._canvas = canvas