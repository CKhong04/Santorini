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

from Aesthetics import colours

class Build:
    def __init__(self, board: GameBoard, valid_build: list, label):
        # self.selected_coord = selected_coord #coordinate being built on
        self._board = board
        self._valid_build = valid_build
        self.click_count = 0
        self._label = label
        # self.row, self.col = selected_coord.get_coordinate()
        # self._board.get_coordinate[self.row, self.col]

        self.levels = {
            1: "#D3D3D3",  # Light Gray
            2: "#A9A9A9",  # Dark Gray
            3: "#696969",  # Dim Gray
            4: "white"   # Reset color to light gray after 4 clicks
        }

    def build(self, label):
        # check if existing tower
        # check tower height
        label = self._label

        valid_builds = self._valid_build
        
        if valid_builds is None:
            messagebox.showinfo("No Valid Builds", "No valid places to build.")
            return

        label.config(text="Please choose a coordinate to build on.")
        self._window.wait_variable(self._waiting)

        selected_coord = self._board.get_selected_coordinate()

        if selected_coord not in valid_builds:
            messagebox.showinfo("Invalid Build", "Please select a valid coordinate to build on.")
            return

        self.click_count = self._board[self.row][self.col]
        self.click_count += 1
        self._board[self.row][self.col] = self.click_count


        if selected_coord.get_tower_occupied() == True:
            tower_list = selected_coord.get_tower._get_block_list
            if len(tower_list) == 3 :
                tower_list.append(d.Dome(selected_coord))
                selected_coord.get_tower.set_has_dome(True)
                visual_rep = ""

                self._board.get_coordinate(self.row,self.col).config(bg=self.levels[self.click_count], text=visual_rep)
                            
                canvas = tk.Canvas(self._board.get_coordinate(self.row, self.col), width=60, height=60, bg=self.levels[self.click_count], highlightthickness=0)
                canvas.place(relx=0.5, rely=0.5, anchor="center")
                canvas.create_oval(10, 10, 50, 50, fill="lightblue", outline="lightblue")

            else:
                tower_list.append(b.Block(selected_coord, len(tower_list)+1))
                # smaller and justified north west
                visual_rep = "* " * self.click_count 
                self._board.get_coordinate(self.row, self.col).config(bg=self.levels[self.click_count], text=visual_rep) 

        elif selected_coord.get_tower_occupied() == False:
            t.Tower(selected_coord).get_block_list().append(b.Block(selected_coord, 1))

