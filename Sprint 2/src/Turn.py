"""
<<Class description>>

Created by: Chaitsee Mankad, 33110301
Date last updated: 30/02/2025

"""

import tkinter as tk
from tkinter import messagebox

import Coordinate
import Player as p

class Turn:
    
    def __init__(self, window, player_num):
        
        # self.__two_move = False # Strategy Design Pattern
        # self.__two_build = False
        self.__valid_coordinates = []
        self.selected_coordinate = 0 # type Coordinate?
        self.player = p.Player(player_num)
        # message box if player wants to use god card

    def select_worker(self):
        return self.selected_worker

    def select_coordinate(self):
        pass

    def build(self):
        # while self.selected_coordinate is not in self.get_valid_moves
            # select_coordinate()
        # else
            #

        pass

    def get_valid_moves(self):
        self.selected_worker