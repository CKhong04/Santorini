"""
A class that represents the Dome that is placed ontop of a tower which has a height of 3 blocks.
Workers build Domes when the tower reaches this height.

Created by: Chaitsee Mankad
Updated by: Carissa Khong, 33111065
Date last updated: 30/04/2025

"""

import Coordinate

class Dome:
    def __init__(self, coordinate: Coordinate):
        self._coord = coordinate