"""
The Artemis class is a concrete implementation of the abstract god class.
Artemis allows the player to whom it is equipped to move twice on their turn.

Functionality is added to get Artemis' power description.

Created by: Carissa Khong, 33111065
Updated by: De-arne Baker, 33106797
Date last updated: 14/05/2025

"""
from .GodCard import GodCard

# Extends god card
class Artemis(GodCard):
    
    @property
    def god_name(self):
        return "Artemis"

    """Returns a string description of Artemis' power."""
    def get_power_description(self):
        return "Your Worker may move one additional time, but not back to its initial space."