"""
The Triton class is a concrete implementation of the abstract god class.
Triton allows the moving worker to move again, so long as the worker is moving
into a perimeter space on the board.

Functionality is added for use of Triton's power and to get its power
description.

Created by: Carissa Khong, 33111065
Date last updated: 14/05/2025

"""
from .GodCard import GodCard

# Extends god card
class Triton(GodCard):
    
    @property
    def god_name(self):
        return "Triton"
    
    """
    use_power() is used to implement Triton's power. It allows a player to move
    again where the position moved to is a perimeter space.
    """
    def use_power(self):
        return "Triton"

    """Returns a string description of Triton's power."""
    def get_power_description(self):
        return "Each time your Worker moves into a perimeter space, it may immediately move again."