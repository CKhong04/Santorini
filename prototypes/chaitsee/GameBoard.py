"""
This prototype aims to replicate the basic functionality of having a player move around a grid game board
This class sets up the game board and runs the program 
Created by: Chaitsee Mankad, 33110301
Date last updated: 03/04/2025

adapted from https://www.youtube.com/watch?v=fDENSpkfFS8
"""

import tkinter as tk
from tkinter import messagebox
import Move as m

class GameBoard:
    def __init__ (self, board_size=3):
        self.board_size = board_size
        self.window = tk.Tk()
        self.window.title('Player Movement Prototype')
        self.board = [[ ' ' for _ in range(self.board_size)] for _ in range(self.board_size)]
        self.current_player = 'X'
        # self.current_position = [1, 1]
        self.create_board_buttons()

        self.move = m.Move(self.board_size)


    def create_board_buttons(self):
        self.buttons = [[tk.Button(self.window, text=' ', font=('Arial', 24), width=3, height=1, 
                                command=lambda row=row, col=col: self.move.move_to_position(self.buttons, row, col)) for col in range(self.board_size)]
                                    for row in range (self.board_size)]
        
        for row in range(self.board_size):
            for col in range(self.board_size):
                    self.buttons[row][col].grid(row=row, column=col)

    def run(self):
        self.window.mainloop()

if __name__ == '__main__':
    board_size = 3
    movement_game = GameBoard(board_size)
    movement_game.run()