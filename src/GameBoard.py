"""
GameBoard is a class which governs the setup and maintenance of the game board.
It includes logic to create the board.

Created by: Carissa Khong, 33111065
Updated by: De-Arne Baker, 33106797
Date last updated: 03/05/2025

"""

import tkinter as tk
from tkmacosx import Button as B

import Coordinate as c
import Aesthetics.colours as colours
import random as r

class GameBoard:

    """
    When GameBoard is instantiated, its board size and empty coordinate list
    should be established. The window where it exists is also passed through.
    """
    def __init__(self, board_size, window, waiting: tk.IntVar):
        #Class variables

        self.board_size = board_size
        self._coordinate = [[] for _ in range(board_size)]
        self.window = window
        self.selected_coordinate = None
        self.waiting = waiting

        #Generate the board
        self._create_coordinates()

    """
    _create_coordinates() is a private method, which generates all of the
    Coordinates and buttons to be used as the game board in the game.
    """          
    def _create_coordinates(self):
        for i in range(self.board_size):
            for j in range(self.board_size):
                self._coordinate[i].append(c.Coordinate(i, j,B(self.window,
                                                            text=' ',
                                                            font=('Arial', 24),
                                                            width = 80,
                                                            height = 80,
                                                            bg = colours.EMPTY_SQUARE_COLOUR,
                                                            command=lambda button = i*self.board_size+j: self._choose_btn_logic(button))
                                                            ))
        for row in range(self.board_size):
            for col in range(self.board_size):
                if col == 0:
                    self._coordinate[row][col].get_button().grid(row=row+2, column=col, padx=(20, 3), pady=(3,3))
                else:
                    self._coordinate[row][col].get_button().grid(row=row + 2, column=col, padx=(3,3), pady=(3,3))
    
    """get_coordinate() is a getter which returns the specified coordinate."""
    def get_coordinate(self, i, j):
        return self._coordinate[i][j]
    
    """
    get_all_coordinates() returns the two dimensional list of coordinates.
    """
    def get_all_coordinates(self):
        return self._coordinate
    
    """
    get_selected_coordinate() returns the selected coordinate.
    """
    def get_selected_coordinate(self):
        return self.selected_coordinate
    
    """
    set_selected_coordinate() sets the selected coordinate to the given
    coordinate.
    """
    def set_selected_coordinate(self, coordinate):
        self.selected_coordinate = coordinate

    """
    _choose_btn_logic() is a private method which is called when a button
    is pressed. 
    """
    def _choose_btn_logic(self, id):
        while True:
            num = r.randint(0, 5)
            if self.waiting.get() !=num:
                self.waiting.set(num)
                break
        i = id // self.board_size
        j = id % self.board_size
        self.set_selected_coordinate(self.get_coordinate(i,j))