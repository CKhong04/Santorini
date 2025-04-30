"""
<<Class description>>

Created by: Chaitsee Mankad, 33110301

Date last updated: 30/04/2025

"""

import tkinter as tk
from tkinter import messagebox

import Coordinate
import Dome as d
import Block as b
import Tower as t
import Player

class Build:
    def __init__(self, selected_coord: Coordinate, player: Player):
        self.selected_coord = selected_coord #coordinate being built on
        self.player = player

    def build(self):
        # check if existing tower
        # check tower height
        if self.selected_coord.get_tower_occupied() == True:
            tower_list = self.selected_coord.get_tower._get_block_list
            if len(tower_list) == 3 :
                tower_list.append(d.Dome(self.selected_coord))
                self.selected_coord.get_tower.set_has_dome(True)
            else:
                tower_list.append(b.Block(self.selected_coord, len(tower_list)+1))
        elif self.selected_coord.get_tower_occupied() == False:
            t.Tower(self.selected_coord).get_block_list().append(b.Block(self.selected_coord, 1))

