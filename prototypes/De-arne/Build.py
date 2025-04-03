"""
This prototype aims to replicate the basic functionality of having a player click a position on the grid game board to build a level.
This class contains the functionality to build on a position on the game board.
Created by: De-arne Baker, 33106797
Date last updated: 3/04/2025

"""
import tkinter as tk
from tkinter import messagebox

class Build:
      
    def __init__(self, board_size=4):
         self.board_size = board_size
         self.board = [[ 0 for _ in range(self.board_size)] for _ in range(self.board_size)]
         #self.buttons = buttons
         self.click_count = 0
         self.levels = {
            1: "#D3D3D3",  # Light Gray
            2: "#A9A9A9",  # Dark Gray
            3: "#696969",  # Dim Gray
            4: "white"   # Reset color to light gray after 4 clicks
        }

    def build_level(self, buttons, row, col):
         visual_rep = "* " * self.click_count 
         buttons[row][col].config(bg=self.levels[self.click_count], text=visual_rep) 

    def build_dome(self, buttons, row, col):
        visual_rep = ""
        buttons[row][col].config(bg=self.levels[self.click_count], text=visual_rep)
                    
        canvas = tk.Canvas(self.buttons[row][col], width=60, height=60, bg=self.levels[self.click_count], highlightthickness=0)
        canvas.place(relx=0.5, rely=0.5, anchor="center")
        canvas.create_oval(10, 10, 50, 50, fill="lightblue", outline="lightblue")
    
    
    def build_on_position(self, buttons, row, col):
            self.click_count = self.board[row][col]
            self.click_count += 1
            self.board[row][col] = self.click_count

            if self.click_count < 4: 
                if self.click_count in self.levels:
                    self.build_level(buttons, row, col)  
            elif self.click_count == 4:
                    self.build_dome(buttons, row, col)
                    
            else:
                messagebox.showerror("Invalid Move", "Max clicks reached for this position. Try again.")