"""
The Demeter class is a concrete implementation of a god class. It allows the
player to whom it is equipped to build twice in one turn.

It provides functionality to use its power and get its power description.

Created by: Carissa Khong, 33111065
Updated by: De-arne Baker, 33106797
Date last updated: 3/05/2025

"""

import tkinter as tk
from tkinter import messagebox
from .GodCard import GodCard

# Extends god card
class Demeter(GodCard):
    """A property to return the god's name."""
    @property
    def god_name(self):
        return "Demeter"

    """
    use_power() provides code to implement Demeter's power, allowing a player
    to build a second time on their turn.
    """
    def use_power(self):
        return "Build"

    """Returns a string description of Demeter's power."""
    def get_power_description(self):
        return "Your Worker may build one additional time, but not on the same space."