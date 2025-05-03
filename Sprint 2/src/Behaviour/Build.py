"""
Build implements the abstract Behaviour class that allows the Worker 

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
    def __init__(self, window, label, game_board, wait_var: tk.IntVar, selected_worker, curr_coordinate,previous_coord):
        self._window = window
        self._label = label
        self._game_board = game_board
        self._waiting = wait_var
        self._selected_worker = selected_worker
        self._curr_coordinate = curr_coordinate
        self._previous_coord = previous_coord

        self._levels = colours.BLOCK_COLOURS

    """
    behaviour() outlines the logic for what should happen when a worker builds on a square.
    """
    def behaviour(self):
    
        if self._selected_worker is not None:

            buildable_coordinates = self.validation()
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
            # Check if previously built on same coordinate
            elif new_coordinate == self._previous_coord:
                messagebox.showinfo("Invalid build", "Please select a different coordinate to build on")
                return
            # Valid builds
            else:

                # select valid coordinate to build on
                if new_coordinate in buildable_coordinates:
                    
                    self.row, self.col = new_coordinate.get_coordinate()
                    # board = self._board.get_all_coordinates()

                    if new_coordinate.get_tower_occupied():
                        tower_list = new_coordinate.get_tower().get_block_list()
                        if len(tower_list) == 3 :
                            self._create_dome(new_coordinate, tower_list)
                        else:
                            self._create_block(new_coordinate, tower_list)
                    else:
                        self._create_tower(new_coordinate)
            return True

    """
    validation() outlines the logic for which squares the worker can build on and appends them to a list.
    """
    def validation(self):
        neighbours = self._selected_worker.get_coordinate().get_neighbours(self._game_board.get_all_coordinates())
        temp = []
        for i in range(len(neighbours)):
            nb = neighbours[i]
            #If a worker is already on the coordinate, cannot move there
            if nb.get_worker_occupied():
                continue
            elif nb.get_tower_occupied() == True:
                if nb.get_tower().get_has_dome():
                    continue
            #Everything else can be appended
            temp.append(nb)
        self._selected_worker.set_valid_builds(temp)
        return temp
    
    """
    _create_dome() is a private helper method for behaviour() to instantiate a Dome and outlines the visual logic pertaining to it.
    """
    def _create_dome(self, new_coordinate, tower_list):
        dome = d.Dome(new_coordinate)
        tower_list.append(dome)
        new_coordinate.get_tower().set_has_dome(True, dome)
        visual_rep = ""

        canvas = tk.Canvas(self._game_board.get_coordinate(self.row, self.col).get_button(), width=60, height=60, bg=self._levels[len(tower_list)], highlightthickness=0)
        canvas.place(relx=0.5, rely=0.5, anchor="center")
        canvas.create_oval(10, 10, 50, 50, fill="lightblue", outline="lightblue")

    """
    _create_block() is a private helper method for behaviour() to instantiate a Block and outlines the visual logic pertaining to it.
    """
    def _create_block(self, new_coordinate, tower_list):
        tower_list.append(b.Block(new_coordinate, len(tower_list)+1))
        # smaller and justified north west
        visual_rep = "* " * len(tower_list) 
        self._game_board.get_coordinate(self.row, self.col).get_button().config(bg=self._levels[len(tower_list)], text=visual_rep) 

    """
    _create_tower() is a private helper method for behaviour() to instantiate a Tower and outlines the visual logic pertaining to it.
    """
    def _create_tower(self, new_coordinate):
        tower = t.Tower()
        new_coordinate.set_tower_occupied(True, tower)
        tower.get_block_list().append(b.Block(new_coordinate, 1)), True
        tower_list = tower.get_block_list()
        #Set visual representation of the tower.
        visual_rep = "* "
        self._game_board.get_coordinate(self.row, self.col).get_button().config(bg=self._levels[len(tower_list)], text=visual_rep, anchor = 'ne') 
