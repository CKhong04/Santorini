"""
BuildAction is an abstract class, which uses the Template Method as a design
pattern for its action and validation methods. This allows the inheriting
subclasses to amend logic as necessary for their different requirements.

Created by: Chaitsee Mankad, 33110301
Updated by: Carissa Khong, 33111065

Date last updated: 22/05/2025
"""

from abc import ABC, abstractmethod
import tkinter as tk
from tkinter import messagebox

import Towers.Dome as d
import Towers.Block as b
import Towers.Tower as t

from Aesthetics import colours

from ..Action import Action

class BuildAction(Action, ABC):
    def __init__(self, window, label, game_board, selected_worker, wait_var: tk.IntVar):
        self._window = window
        self._game_board = game_board
        self._selected_worker = selected_worker
        self._new_coord = None
        self._waiting = wait_var

        self._levels = colours.BLOCK_COLOURS
        label.configure(text="Please choose somewhere to build")

    """
    action() outlines the logic for what should happen when a worker builds on
    a square. It provides a skeleton of the algorithm that should execute each
    time a player builds.
    """
    def action(self):
        self._window.wait_variable(self._waiting)
        self._new_coord = self._game_board.get_selected_coordinate()

        if self._selected_worker is not None:
            build_coords = self.validation()
            coord = self._game_board.get_selected_coordinate()
            if self._check_selected(build_coords, coord) and coord in build_coords:
                self._build_coord(coord)
            else:
                return
            self._check_god_card()
            return True

    """
    _check_selected() takes a list of coordinates and a coordinate, performing
    validation on the list and the coordinate. If this passes, the method
    returns True, otherwise returning False.
    """
    def _check_selected(self, list, coord):
        #Where no valid build squares
        if len(list) == 0:
            messagebox.showinfo("No valid builds", "This worker has no valid builds")
            return False
        # Check invalid build
        elif coord not in list:
            messagebox.showinfo("Invalid build", "Please select a valid coordinate to build on")
            return False
        return True

    """
    _build_coord() builds upon the passed-in coordinate, calling relevant
    helper methods to build the appropriate block/dome/tower.
    """
    def _build_coord(self, coord):
        self._row, self._col = coord.get_coordinate()
        self._new_coord = coord

        if self._new_coord.get_tower_occupied():
            if len(self._new_coord.get_tower().get_block_list()) == 3 :
                self._create_dome()
            else:
                self._create_block()
        else:
            self._create_tower()

    @abstractmethod
    def _check_god_card(self):
        pass

    """
    validation() acts as a skeleton method for validating build movement for
    each player. It makes relevant calls to helper methods.
    """
    def validation(self):
        neighbours = self._selected_worker.get_coordinate().get_neighbours(self._game_board.get_all_coordinates())
        temp = []
        for i in range(len(neighbours)):
            if self._check_neighbour(neighbours[i]):
                temp.append(neighbours[i])
        self._selected_worker.set_valid_builds(temp)
        return self._check_extra_build(temp)
    
    """
    _check_neighbour() validates the passed-in neighbour, returning True if it
    passes. If the validation fails, return False.
    """
    def _check_neighbour(self, neighbour):
        #If a worker is already on the coordinate, cannot move there
        if neighbour.get_worker_occupied():
            return False
        elif neighbour.get_tower_occupied() == True:
            if neighbour.get_tower().get_has_dome():
                return False
        return True

    @abstractmethod
    def _check_extra_build(self, neighbours):
        pass

    """
    _create_dome() is a private helper method for action() to instantiate a Dome and outlines the visual logic pertaining to it.
    """
    def _create_dome(self):
        dome = d.Dome(self._new_coord)
        self._new_coord.get_tower().set_has_dome(True)
        tower_list = self._new_coord.get_tower().get_block_list()
        tower_list.append(dome)

        canvas = tk.Canvas(self._game_board.get_coordinate(self._row, self._col).get_button(), width=60, height=60, bg=self._levels[len(tower_list)], highlightthickness=0)
        canvas.place(relx=0.5, rely=0.5, anchor="center")
        canvas.create_oval(10, 10, 50, 50, fill=colours.DOME_COLOUR, outline=colours.DOME_COLOUR)

    """
    _create_block() is a private helper method for action() to instantiate a Block and outlines the visual logic pertaining to it.
    """
    def _create_block(self):
        tower_list = self._new_coord.get_tower().get_block_list()
        tower_list.append(b.Block(self._new_coord, len(tower_list)+1))
        visual_rep = "* " * len(tower_list) 
        self._game_board.get_coordinate(self._row, self._col).get_button().config(bg=self._levels[len(tower_list)], text=visual_rep) 

    """
    _create_tower() is a private helper method for action() to instantiate a Tower and outlines the visual logic pertaining to it.
    """
    def _create_tower(self):
        tower = t.Tower()
        self._new_coord.set_tower_occupied(True, tower)
        tower.get_block_list().append(b.Block(self._new_coord, 1)), True
        tower_list = tower.get_block_list()
        #Set visual representation of the tower.
        visual_rep = "* "
        self._game_board.get_coordinate(self._row, self._col).get_button().config(bg=self._levels[len(tower_list)], text=visual_rep, anchor = 'ne') 
