"""
This prototype aims to have a button to press to indicate that a player has finished their turn
and the next player will have their turn.

Created by: Carissa Khong, 33111065
Date last updated: 29/03/2025
"""

import tkinter as tk
from tkinter.font import BOLD, Font
from tkinter.ttk import Style
import colours as c
import PlayerShapes as shape


class Display(tk.Frame):
    
    def __init__(self):
        #Default values
        self.numPlayers = 2
        self.player = 1
        self.numRows = 3

        tk.Frame.__init__(self)
        self.grid()
        self.master.title('Prototype')
        self.style = Style(self.master)

        #Create the grid for the gameboard
        self.main_grid = tk.Frame(self, bg = c.GRID_COLOUR, bd = 3, width = self.numRows * 50, height = self.numRows * 50)
        self.main_grid.grid(pady=(40, 0), padx=(20, 0))
        self.create_gui()
        #shape()

        self.mainloop()

    def btn_finish_clicked(self):
        if self.player != self.numPlayers:
            self.player += 1
        else:
            self.player = 1
        self.turnLbl.configure(text = f"It is Player {self.player}'s turn.")

    def create_gui(self):
        self.cells = []
        for i in range(self.numRows):
            row = []
            for j in range(self.numRows):
                cell_frame = tk.Frame(self.main_grid, bg = c.EMPTY_SQUARE_COLOUR, width=50, height = 50)
                cell_frame.grid(row = i, column = j, padx = 5, pady = 5)
                cell_number = tk.Label(self.main_grid, bg = c.EMPTY_SQUARE_COLOUR)
                cell_number.grid(row = i, column = j)
                cell_data = {"frame": cell_frame, "number": cell_number}
                row.append(cell_data)
            self.cells.append(row)

        #Create a label identifying whose turn it is
        turnFrame = tk.Frame(self)
        turnFrame.place(relx = 0.5, y = 15, anchor = "center")
        self.turnLbl = tk.Label(turnFrame, text = f"It is Player {self.player}'s turn.")
        self.turnLbl.grid(row=0)

        #Create the button which says 'Finish Turn'
        btnFinishTurn = tk.Button(self.master, text = "Finish Turn", command = self.btn_finish_clicked)
        btnFinishTurn.grid(pady = (20, 0), padx = (20, 0))

if __name__ == "__main__":
    #Call the Display
    Display = Display()