"""
This prototype aims to replicate the basic functionality of having a player move around a grid game board
Created by: Chaitsee Mankad, 33110301
Date last updated: 31/03/2025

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

        # self.update_position = move.update_position(self.buttons)
        # self.move_to_position = move.move_to_position()


    def create_board_buttons(self):
        self.buttons = [[tk.Button(self.window, text=' ', font=('Arial', 24), width=3, height=1, 
                                command=lambda row=row, col=col: self.move.move_to_position(self.buttons, row, col)) for col in range(self.board_size)]
                                    for row in range (self.board_size)]
        
        for row in range(self.board_size):
            for col in range(self.board_size):
                    self.buttons[row][col].grid(row=row, column=col)

    # def make_move(self, row, col):
    #     if self.board[row][col] == ' ':
    #         self.board[row][col] = self.current_player
    #         self.buttons[row][col].config(text=self.current_player)
    #     else:
    #         messagebox.showerror(
    #             "Invalid Move", "Cell already taken. Try again."
    #         )

    # def update_position(self):
    #     for i in range(self.board_size):
    #         for j in range(self.board_size):
    #             self.board[i][j] = ' '
    #             self.buttons[i][j].config(text=' ')
    #     row, col = self.current_position
    #     self.board[row][col] = 'X'
    #     self.buttons[row][col].config(text='X')

    # def move_to_position(self, row, col):
    #     if self.board[row][col] == ' ':
    #         self.current_position = [row, col]
    #         self.update_position()
    #     else:
    #         messagebox.showerror(
    #             "Invalid Move", "Cell already taken. Try again."
    #         )

    # def is_full(self):
    #     return all(all(cell != ' ' for cell in row) for row in self.board)

    # def reset_game(self):
    #     for i in range(self.board_size):
    #         for j in range(self.board_size):
    #             self.board[i][j] = ' '
    #             self.buttons[i][j].config(text= ' ')

    def run(self):
        self.window.mainloop()

if __name__ == '__main__':
    board_size = 3
    movement_game = GameBoard(board_size)
    movement_game.run()