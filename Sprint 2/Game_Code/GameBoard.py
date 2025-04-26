"""
GameBoard is a class which governs the setup and maintenance of the game board.
It includes logic to create the board.

Created by: Carissa Khong, 33111065
Updated by: 
Date last updated: 17/04/2025

"""

import tkinter as tk
from tkinter import messagebox
import Coordinate as c
import colours

class GameBoard:

    def __init__(self, board_size, window):
        #Class variables

        self.board_size = board_size
        self.buttons = [[] for _ in range(board_size)]
        self.board = [[] for _ in range(board_size)]
        self.coordinate = [[] for _ in range(board_size)]
        self.window = window

        self.__create_board()
    
    def __create_board(self):
        for row in range(self.board_size):
            for col in range(self.board_size):
                self.buttons[row].append(tk.Button(self.window,
                                    text=' ',
                                    font=('Arial', 24),
                                    width=3,
                                    height = 1,
                                    bg = colours.EMPTY_SQUARE_COLOUR
                                    ) #Button programming to be added)
                )
        
        for row in range(self.board_size):
            for col in range(self.board_size):
                self.buttons[row][col].grid(row=row, column= col)

        self.__create_coordinates()
                
    def __create_coordinates(self):
        for i in range(self.board_size):
            for j in range(self.board_size):
                self.coordinate[i].append(c.Coordinate(i, j))
