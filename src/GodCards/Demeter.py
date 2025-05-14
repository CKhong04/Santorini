"""
The Demeter class is a concrete implementation of a god class. It allows the
player to whom it is equipped to build twice in one turn.

It provides functionality to get its power description.

Created by: Carissa Khong, 33111065
Updated by: De-arne Baker, 33106797
Date last updated: 14/05/2025

"""

from .GodCard import GodCard

# Extends god card
class Demeter(GodCard):
    """A property to return the god's name."""
    @property
    def god_name(self):
        return "Demeter"

    """Returns a string description of Demeter's power."""
    def get_power_description(self):
        return "Your Worker may build one additional time, but not on the same space."