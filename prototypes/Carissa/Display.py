"""
This prototype aims to have a button to press to indicate that a player has finished their turn
and the next player will have their turn.

Created by: Carissa Khong, 33111065
Date last updated: 03/04/2025
"""

import tkinter as tk
from tkinter.font import BOLD
from tkinter import messagebox
import colours as c
import PlayerShapes as ps
import random as r


class Display():
    
    def __init__(self):
        #Default values
        self.window = tk.Tk()
        self.numPlayers = 2
        self.player = 1
        self.numCells = 3
        self.cellsUsed = []

        self.playShape = []

        self.window.title('Prototype')
        self.window.geometry('500x400')

        #Create the grid for the gameboard
        self.buttons = [[] for _ in range(self.numCells)]
        self.create_gui()

        self.window.mainloop()

    def btn_finish_clicked(self):
        if self.player != self.numPlayers:
            self.player += 1
        else:
            self.player = 1
        self.turnLbl.configure(text = f"It is Player {self.player}'s turn.")

    def create_gui(self):

        #Create a label identifying whose turn it is
        self.turnLbl = tk.Label(self.window, text = f"It is Player {self.player}'s turn.")
        self.turnLbl.place(relx = 0.5, rely = 0.06, anchor="center")

        for row in range(self.numCells):
            for col in range(self.numCells):
                self.buttons[row].append(tk.Button(self.window, width = 4, height = 4, bg = c.EMPTY_SQUARE_COLOUR))
                self.buttons[row][col].place(x=col * 70+20, y = row*70+40)

        #Create the button which says 'Finish Turn'
        btnFinishTurn = tk.Button(self.window, text = "Finish Turn", command = self.btn_finish_clicked)
        btnFinishTurn.place(relx = 0.5, y = self.numCells*70+80, anchor="center")

        #Create button to open the shape window.
        self.btnPlayerChoice = tk.Button(self.window, text = "Click to open player choice window", command = self.open_shape_window)
        self.btnPlayerChoice.place(relx = 0.5, y = self.numCells*70 + 110, anchor="center")

    def open_shape_window(self):
        if len(list(filter(None, self.playShape)))+1 > self.numPlayers:
            messagebox.showerror( message = "All players have chosen their shape/colour.")
            self.btnPlayerChoice.destroy()
            self.btnShapePlace = tk.Button(self.window, text = "Click to place player shapes.", command = self.place_shape)
            self.btnShapePlace.place(x=40, y = self.numCells * 70 + 110)
            return
        shapeWindow = tk.Toplevel(self.window)
        shapeWindow.title(f"Player {len(list(filter(None, self.playShape)))+1}'s Design Choice")
        shapeWindow.geometry("300x200")

        #Create label to tell player what to do
        labelInstr = tk.Label(shapeWindow, text = f"Player {len(list(filter(None, self.playShape)))+1}, please choose a shape and colour:")
        labelInstr.grid(pady = (10, 0), padx = (20, 0))
        ps.PlayerShapes(shapeWindow, self.playShape)
    
    def place_shape(self):
        for m in range(self.numPlayers):
            for _ in range(2):
                while True:
                    x = r.randint(0, self.numCells-1)
                    y = r.randint(0, self.numCells-1)
                    if (x, y) in self.cellsUsed:
                        pass
                    else:
                        break
                self.cellsUsed.append((x, y))
                canvas = tk.Canvas(self.buttons[x][y], width = 70, height = 70, bg = c.EMPTY_SQUARE_COLOUR)
                shape = ps.PlayerShapes(self.window)
                shape.create_shape(self, m, canvas)
        
        self.btnShapePlace.destroy()
            
if __name__ == "__main__":
    #Call the Display
    Display()