"""
This prototype aims to replicate the basic functionality of having a player click a position on the grid game board to build a level
Created by: De-arne Baker, 33106797
Date last updated: 2/04/2025

"""

import tkinter as tk
from tkinter import messagebox

class BuildingGUI:
    def __init__(self, board_size=4):
        self.board_size = board_size
        self.window = tk.Tk()
        self.window.title('Building Prototype')

        self.board = [[0 for _ in range(self.board_size)] for _ in range(self.board_size)]

        self.levels = {
            1: "#D3D3D3",  # Light Gray
            2: "#A9A9A9",  # Dark Gray
            3: "#696969",  # Dim Gray
            4: "white"   # Reset color to light gray after 4 clicks
        }

        self.create_board_buttons()

    def create_board_buttons(self):
        self.buttons = [[tk.Button(self.window, 
                                   text=' ', 
                                   font=('Arial', 24), 
                                   width=6, 
                                   height=3,
                                   bg="white",
                                   command=lambda row=row, col=col: self.build_on_position(row, col))
                         for col in range(self.board_size)] for row in range(self.board_size)]

        for row in range(self.board_size):
            for col in range(self.board_size):
                self.buttons[row][col].grid(row=row, column=col)

    def build_on_position(self, row, col):
        click_count = self.board[row][col]
        click_count += 1
        self.board[row][col] = click_count

        if click_count < 4: 
            if click_count in self.levels:
                visual_rep = "* " * click_count 
                self.buttons[row][col].config(bg=self.levels[click_count], text=visual_rep) 
        elif click_count == 4:
                visual_rep = ""
                self.buttons[row][col].config(bg=self.levels[click_count], text=visual_rep)
                
                canvas = tk.Canvas(self.buttons[row][col], width=60, height=60, bg=self.levels[click_count], highlightthickness=0)
                canvas.place(relx=0.5, rely=0.5, anchor="center")
                canvas.create_oval(10, 10, 50, 50, fill="lightblue", outline="lightblue")
                
        else:
            messagebox.showerror("Invalid Move", "Max clicks reached for this position. Try again.")

    def run(self):
        self.window.mainloop()

if __name__ == '__main__':
    board_size = 1  
    game = BuildingGUI(board_size)
    game.run()
