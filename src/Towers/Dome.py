"""
A class that represents the Dome that is placed ontop of a tower which has a height of 3 blocks.
Workers build Domes when the tower reaches this height.

Created by: Chaitsee Mankad
Date last updated: 30/04/2025

"""

import tkinter as tk
from tkinter import messagebox

import Coordinate

class Dome:
    def __init__(self, coordinate: Coordinate):
        self._coord = coordinate