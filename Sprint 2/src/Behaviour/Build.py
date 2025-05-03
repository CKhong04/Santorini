"""
<<Class description>>

Created by: Chaitsee Mankad, 33110301

Date last updated: 30/04/2025

"""

import tkinter as tk
from tkinter import messagebox

import Coordinate
import Towers.Dome as d
import Towers.Block as b
import Towers.Tower as t
import Player
import GameBoard

class Build:
    def __init__(self, selected_coord: Coordinate, player: Player, board: GameBoard):
        self.selected_coord = selected_coord #coordinate being built on
        self.player = player
        self._board = board

        self.click_count = 0
        self.row, self.col = selected_coord.get_coordinate()
        # self._board.get_coordinate[self.row, self.col]

        self.levels = {
            1: "#D3D3D3",  # Light Gray
            2: "#A9A9A9",  # Dark Gray
            3: "#696969",  # Dim Gray
            4: "white"   # Reset color to light gray after 4 clicks
        }

    def build(self):
        # check if existing tower
        # check tower height

        self.click_count = self._board[self.row][self.col]
        self.click_count += 1
        self._board[self.row][self.col] = self.click_count


        if self.selected_coord.get_tower_occupied() == True:
            tower_list = self.selected_coord.get_tower._get_block_list
            if len(tower_list) == 3 :
                tower_list.append(d.Dome(self.selected_coord))
                self.selected_coord.get_tower.set_has_dome(True)
                visual_rep = ""
                
                self._board.get_coordinate(self.row,self.col).config(bg=self.levels[self.click_count], text=visual_rep)
                            
                canvas = tk.Canvas(self._board.get_coordinate(self.row, self.col), width=60, height=60, bg=self.levels[self.click_count], highlightthickness=0)
                canvas.place(relx=0.5, rely=0.5, anchor="center")
                canvas.create_oval(10, 10, 50, 50, fill="lightblue", outline="lightblue")

            else:
                tower_list.append(b.Block(self.selected_coord, len(tower_list)+1))
                visual_rep = "* " * self.click_count 
                self._board.get_coordinate(self.row, self.col).config(bg=self.levels[self.click_count], text=visual_rep) 

        elif self.selected_coord.get_tower_occupied() == False:
            t.Tower(self.selected_coord).get_block_list().append(b.Block(self.selected_coord, 1))

