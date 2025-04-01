import tkinter as tk
from tkinter import messagebox
import colours as c

class PlayerShapes(tk.Frame):
    def __init__(self, window, list):
        self.window = window
        self.canvas = tk.Canvas(window)
        self.list = list
        self.shape_selec = None
        self.colour_selec = None

        colourOptions = ["purple", "red", "yellow", "green", "blue", "pink"]
        shapeOptions = ["triangle", "cross", "circle", "semicircle" ]

        menuColour = tk.StringVar(window)
        menuColour.set("Select player colour:")

        menuShape = tk.StringVar(window)
        menuShape.set("Select player shape:")

        #Create Colour Dropdown menu
        dropCol = tk.OptionMenu(self.window, menuColour, *colourOptions, command = self.callback_colour)
        dropCol.grid(pady = (20, 0), padx = (20, 0))

        #Create Shape Dropdown menu
        drop_sha = tk.OptionMenu(self.window, menuShape, *shapeOptions, command = self.callback_shape)
        drop_sha.grid(pady = (10, 0), padx = (20, 0))

        #Create 'Ok' Button
        btnOk = tk.Button(self.window, text="Ok", command=self.btn_ok_clicked)
        btnOk.grid(pady = (30, 0), padx = (0, 0))
    
    def btn_ok_clicked(self):
        if self.shape_selec is not None and self.colour_selec is not None:
            self.list.append((self.shape_selec, self.colour_selec))
            self.window.destroy(),
        else:
            messagebox.showinfo(title = "Error", message = "Please select a colour and shape.")

    def callback_colour(self, selection):
        self.colour_selec = selection

    def callback_shape(self, selection):
        self.shape_selec = selection
        self.canvas.delete('all')
        if self.shape_selec == "triangle":
            self.triangle(self.colour_selec)
        elif self.shape_selec == "circle":
            self.circle(self.colour_selec)
        elif self.shape_selec == "cross":
            self.cross(self.colour_selec)
        else:
            self.semicircle(self.colour_selec)

    def triangle(self, col):
        points = [5, 35, 20, 5, 35, 35]
        self.canvas.create_polygon(points, outline = "black", fill = c.PLAYER_COLOUR_OPTIONS[col], width =2)
        self.canvas.grid(padx = (120, 0), pady = (20, 0))
    
    def circle(self, col):
        self.canvas.create_oval(5, 5, 35, 35, outline = "black", fill = c.PLAYER_COLOUR_OPTIONS[col], width = 2)
        self.canvas.grid(padx = (120, 0), pady = (20, 0))
    
    def cross(self, col):
        points = [5, 15, 15, 15, 15, 5, 25, 5, 25, 15, 35, 15, 35, 25, 25, 25, 25, 35, 15, 35, 15, 25, 5, 25]
        self.canvas.create_polygon(points, outline="black", fill = c.PLAYER_COLOUR_OPTIONS[col], width = 2)
        self.canvas.grid(padx = (120, 0), pady = (20, 0))

    def semicircle(self, col):
        self.canvas.create_arc(5, 14, 35, 44, extent = 180, outline = "black", fill = c.PLAYER_COLOUR_OPTIONS[col], width = 2)
        self.canvas.grid(padx = (120, 0), pady = (20, 0))