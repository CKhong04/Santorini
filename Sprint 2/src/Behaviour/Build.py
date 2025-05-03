"""
<<Class description>>

Created by: Chaitsee Mankad, 33110301
Updated by: Carissa Khong, 33111065

Date last updated: 03/05/2025

"""

import tkinter as tk
from tkinter import messagebox

import Towers.Dome as d
import Towers.Block as b
import Towers.Tower as t

from Aesthetics import colours

from .Behaviour import Behaviour

class Build(Behaviour):
    def __init__(self, window, label, game_board, wait_var: tk.IntVar, selected_worker, curr_coordinate):
        self._window = window
        self._label = label
        self._game_board = game_board
        self._waiting = wait_var
        self._selected_worker = selected_worker
        self._curr_coordinate = curr_coordinate

        self._levels = colours.BLOCK_COLOURS


    def behaviour(self):
    
        if self._selected_worker is not None:
        
            # select coordinate to build on
            self._label.configure(text="Please choose a coordinate to build on")
            
            #Wait until player clicks a button, changing the value of _waiting.
            self._window.wait_variable(self._waiting)

            buildable_coordinates = self.get_valid_build()
            new_coordinate = self._game_board.get_selected_coordinate()

            #Perform validation, if it does not pass, return None, allowing the
            #calling class to call new behaviour.

            #Where no valid build squares
            if buildable_coordinates is None:
                messagebox.showinfo("No valid builds", "This worker has no valid builds")
                return
            # Check invalid build
            elif new_coordinate not in buildable_coordinates:
                messagebox.showinfo("Invalid build", "Please select a valid coordinate to build on")
                return
            # Valid builds
            else:

                # select valid coordinate to build on
                if new_coordinate in buildable_coordinates:
                    
                    self.row, self.col = new_coordinate.get_coordinate()
                    # board = self._board.get_all_coordinates()

                    if new_coordinate.get_tower_occupied() == True:
                        tower_list = new_coordinate.get_tower.get_block_list()
                        if len(tower_list) == 3 :
                            tower_list.append(d.Dome(new_coordinate))
                            new_coordinate.get_tower.set_has_dome(True)
                            visual_rep = ""

                            self._game_board.get_coordinate(self.row,self.col).config(bg=self._levels[len(tower_list)], text=visual_rep)
                            # 
                            canvas = tk.Canvas(self._game_board.get_coordinate(self.row, self.col), width=60, height=60, bg=self._levels[len(tower_list)], highlightthickness=0)
                            canvas.place(relx=0.5, rely=0.5, anchor="center")
                            canvas.create_oval(10, 10, 50, 50, fill="lightblue", outline="lightblue")

                        else:
                            tower_list.append(b.Block(new_coordinate, len(tower_list)+1))
                            # smaller and justified north west
                            visual_rep = "* " * len(tower_list) 
                            self._game_board.get_coordinate(self.row, self.col).get_button().config(bg=self._levels[len(tower_list)], text=visual_rep) 

                    elif new_coordinate.get_tower_occupied() == False:
                        tower = t.Tower(new_coordinate)
                        tower.get_block_list().append(b.Block(new_coordinate, 1)), True
                        new_coordinate.set_tower_occupied(tower, True)
                        tower_list = tower.get_block_list()

                        visual_rep = "* " * len(tower_list) 
                        self._game_board.get_coordinate(self.row, self.col).get_button().config(bg=self._levels[len(tower_list)], text=visual_rep, anchor = 'ne') 


    def validation(self):
        neighbours = self._curr_coordinate.get_neighbours(self._game_board.get_all_coordinates())
        temp = []
        for i in range(len(neighbours)):
            nb = neighbours[i]
            #If a worker is already on the coordinate, cannot move there
            if nb.get_worker_occupied():
                continue
            #Both the neighbour and current coordinate have towers on them
            elif nb.get_tower_occupied() and self._curr_coordinate.get_tower_occupied():
                #Check if the neighbouring tower is two or more levels above the current.
                    if len(nb.get_tower().get_block_list()) > len(self._curr_coordinate.get_tower().get_block_list() + 1):
                        continue
            #Only the neighbouring coordinate has a tower
            elif nb.get_tower_occupied():
                if len(nb.get_tower().get_block_list()) >= 2:
                    continue
            #Everything else can be appended
            else:
                temp.append(nb)
        self._selected_worker.set_valid_builds(temp)
        return temp