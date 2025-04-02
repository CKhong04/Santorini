import tkinter as tk
from tkinter import messagebox

class Move:

    def __init__ (self, board_size=3):
        self.board_size = board_size
        self.board = [[ ' ' for _ in range(self.board_size)] for _ in range(self.board_size)]
        self.current_player = 'X'
        self.current_position = [1, 1]

    def update_position(self, buttons):
        for i in range(self.board_size):
            for j in range(self.board_size):
                self.board[i][j] = ' '
                buttons[i][j].config(text=' ')
        row, col = self.current_position
        self.board[row][col] = 'X'
        buttons[row][col].config(text='X')

    def move_to_position(self, buttons, row, col):
        if self.board[row][col] == ' ':
            self.current_position = [row, col]
            self.update_position(buttons)
        else:
            messagebox.showerror(
                "Invalid Move", "Cell already taken. Try again."
            )

    