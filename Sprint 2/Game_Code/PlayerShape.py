"""
PlayerShape is a class with functionality for creating the shapes of the
players' workers. There are four different shapes and six different colours
available for players to choose from.

Created by: Carissa Khong, 33111065
Date last updated: 26/04/2025

"""

import tkinter as tk
from tkinter import messagebox
import colours as c

class PlayerShape(tk.Frame):
    
    def __init__(self, window, play_shape=None):
        self.window = window
        self.canvas = tk.Canvas(window, height = 50, width = 50)
        if play_shape is not None:
            self.play_shape = play_shape
        self.shape_selec = None
        self.colour_selec = None
        self.ok_gen = False

        colour_options = ["blue", "green", "pink", "purple", "red", "yellow"]
        shape_options = ["cross", "oval", "semicircle", "triangle"]

        menu_colour = tk.StringVar(window)
        menu_colour.set("Select player colour:")

        menu_shape = tk.StringVar(window)
        menu_shape.set("Select player shape:")

        if play_shape is not None:
            #Create Colour Dropdown menu
            drop_col = tk.OptionMenu(self.window, menu_colour, *colour_options, command = self.callback_colour)
            drop_col.grid(row=1, column = 0)

            #Create Shape Dropdown menu
            drop_sha = tk.OptionMenu(self.window, menu_shape, *shape_options, command = self.callback_shape)
            drop_sha.grid(row = 2, column = 0)
    
    def btn_ok_clicked(self):
        self.play_shape = (self.shape_selec, self.colour_selec)
        self.window.destroy()

    def callback_colour(self, selection):
        self.colour_selec = selection
        if self.shape_selec is not None:
            self.generate_image()

    def callback_shape(self, selection):
        self.shape_selec = selection
        if self.colour_selec is not None:
            self.generate_image()
    
    def generate_image(self):
        self.canvas.delete('all')
        if self.shape_selec == "triangle":
            self.triangle(self.colour_selec)
        elif self.shape_selec == "oval":
            self.oval(self.colour_selec)
        elif self.shape_selec == "cross":
            self.cross(self.colour_selec)
        else:
            self.semicircle(self.colour_selec)
        
        if self.ok_gen is False:
            #Create 'Ok' Button to lock in choice.
            btnOk = tk.Button(self.window, text="Ok", command=self.btn_ok_clicked)
            btnOk.grid(row = 4, column = 0, pady = (0, 0))
            self.ok_gen = True

    def triangle(self, col, canvas = None):
        points = [20, 40, 35, 10, 50, 40]
        if canvas is None:
            can = self.canvas
        else:
            can = canvas
        can.create_polygon(points, outline = "black", fill = c.PLAYER_COLOUR_OPTIONS[col], width =2)
        can.grid(row = 3, column = 0)
    
    def oval(self, col, canvas = None):
        if canvas is None:
            can = self.canvas
        else:
            can = canvas
        can.create_oval(20, 20, 50, 35, outline = "black", fill = c.PLAYER_COLOUR_OPTIONS[col], width = 2)
        can.grid(row = 3, column = 0)
    
    def cross(self, col, canvas = None):
        points = [20, 30, 30, 30, 30,20, 40, 20, 40, 30, 50, 30, 50, 40, 40, 40, 40, 50, 30, 50, 30, 40, 20, 40]
        if canvas is None:
            can = self.canvas
        else:
            can = canvas
        can.create_polygon(points, outline="black", fill = c.PLAYER_COLOUR_OPTIONS[col], width = 2)
        can.grid(row = 3, column = 0)

    def semicircle(self, col, canvas = None):
        if canvas is None:
            can = self.canvas
        else:
            can = canvas
        can.create_arc(20, 24, 50, 54, extent = 180, outline = "black", fill = c.PLAYER_COLOUR_OPTIONS[col], width = 2)
        can.grid(row = 3, column = 0)

    def create_shape(self, other, playNum, canvas):
        if other.players.get_shape()[0] == "triangle":
            self.triangle(other.players.get_shape()[1], canvas)
        elif other.players.get_shape()[0] == "oval":
            self.oval(other.players.get_shape()[1], canvas)
        elif other.players.get_shape()[0] == "cross":
            self.cross(other.players.get_shape()[1], canvas)
        else:
            self.semicircle(other.players.get_shape()[1], canvas)