"""
This prototype aims to have a button to press to indicate that a player has finished their turn
and the next player will have their turn.

Created by: Carissa Khong, 33111065
Date last updated: 29/03/2025
"""

import tkinter as tk
from tkinter.font import BOLD, Font
from tkinter.ttk import Style


class Prototype:
    
    def __init__(self, window):
        #Default values
        self.numPlayers = 2
        self.player = 1

        self.window = window
        self.style = Style(self.window)

        #Create a label displaying the name of the game
        self.bold25 = Font(self.window, size=25, weight=BOLD)
        self.titleLbl = tk.Label(self.window, text = "Welcome to Santorini!", font=self.bold25)
        self.titleLbl.grid(column = 0, row = 0)

        #Create a label identifying whose turn it is
        self.normal = Font(self.window, size=15)
        self.turnLbl = tk.Label(self.window, text = f"It is Player {self.player}'s turn.", font=self.normal)
        self.turnLbl.grid(column=0, row=1)

        btnFinishTurn = tk.Button(self.window, text = "Finish Turn", command = self.btn_finish_clicked)
        btnFinishTurn.grid(column=0, row=3)

    def btn_finish_clicked(self):
        if self.player != self.numPlayers:
            self.player += 1
        else:
            self.player = 1
        self.turnLbl.config(text = f"It is Player {self.player}'s turn.")


if __name__ == "__main__":
    gameWindow = tk.Tk()
    gameWindow.title("Finish turn prototype")

    #Set window size
    gameWindow.geometry('400x200')

    #Call the prototype
    prototype = Prototype(gameWindow)

    gameWindow.mainloop()