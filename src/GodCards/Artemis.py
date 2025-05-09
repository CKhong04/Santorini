"""
The Artemis class is a concrete implementation of the abstract god class.
Artemis allows the player to whom it is equipped to move twice on their turn.

Functionality is added for use of Artemis' power and to get its power
description.

Created by: Carissa Khong, 33111065
Updated by: De-arne Baker, 33106797
Date last updated: 3/05/2025

"""
from .GodCard import GodCard
import tkinter as tk
from tkinter import messagebox

# Extends god card
class Artemis(GodCard):
    
    @property
    def god_name(self):
        return "Artemis"
    
    """
    use_power() is used to implement Artemis' power. It allows a player to move
    an extra time on their own turn if chosen.
    """
    def use_power(self):
        return "Move"

    """Returns a string description of Artemis' power."""
    def get_power_description(self):
        return "Your Worker may move one additional time, but not back to its initial space."