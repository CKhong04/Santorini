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
import Worker
import GameBoard

from Aesthetics import colours

class Build:
    def __init__(self, _game_board: GameBoard, worker: Worker, label):
        # self.selected_coord = selected_coord #coordinate being built on
        self._game_board = _game_board
        self.worker = worker
        self.click_count = 0
        self._label = label
        # self.row, self.col = selected_coord.get_coordinate()
        # self._board.get_coordinate[self.row, self.col]

        self.levels = {colours.BLOCK_COLOURS}


    def build(self, label):
    
        # select worker to build
        label.configure(text="Please choose a worker to build")
        
        self._window.wait_variable(self._waiting) # wait until worker is selected

        self._curr_coordinate = self._game_board.get_selected_coordinate()
        self.select_worker()

        if self._selected_worker is not None:
        
            # select coordinate to build on
            label.configure(text="Please choose a coordinate to build on")
            
            self._window.wait_variable(self._waiting)

            movable_coordinates = self.get_valid_build()
            new_coordinate = self._game_board.get_selected_coordinate()

        
            # no valid moves 
            if movable_coordinates is None:
                messagebox.showinfo("No valid builds", "This worker has no valid builds")
                return
            # chick invalid build
            elif new_coordinate not in movable_coordinates:
                messagebox.showinfo("Invalid build", "Please select a valid coordinate to build on")
                return
            # valid moves
            else:

                # select valid coordinate to build to
                if new_coordinate in movable_coordinates:
                    
                    self.row, self.col = new_coordinate.get_coordinate()
                    # board = self._board.get_all_coordinates()

                    if new_coordinate.get_tower_occupied() == True:
                        tower_list = new_coordinate.get_tower.get_block_list()
                        if len(tower_list) == 3 :
                            tower_list.append(d.Dome(new_coordinate))
                            new_coordinate.get_tower.set_has_dome(True)
                            visual_rep = ""

                            self._game_board.get_coordinate(self.row,self.col).config(bg=self.levels[len(tower_list)], text=visual_rep)
                            # 
                            canvas = tk.Canvas(self._game_board.get_coordinate(self.row, self.col), width=60, height=60, bg=self.levels[len(tower_list)], highlightthickness=0)
                            canvas.place(relx=0.5, rely=0.5, anchor="center")
                            canvas.create_oval(10, 10, 50, 50, fill="lightblue", outline="lightblue")

                        else:
                            tower_list.append(b.Block(new_coordinate, len(tower_list)+1))
                            # smaller and justified north west
                            visual_rep = "* " * len(tower_list) 
                            self._game_board.get_coordinate(self.row, self.col).get_button().config(bg=self.levels[len(tower_list)], text=visual_rep) 

                    elif new_coordinate.get_tower_occupied() == False:
                        tower = t.Tower(new_coordinate)
                        tower.get_block_list().append(b.Block(new_coordinate, 1)), True
                        new_coordinate.set_tower_occupied(tower, True)
                        tower_list = tower.get_block_list()

                        visual_rep = "* " * len(tower_list) 
                        self._game_board.get_coordinate(self.row, self.col).get_button().config(bg=self.levels[len(tower_list)], text=visual_rep, ) 
