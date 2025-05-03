"""
PlayerShape is a class with functionality for creating the shapes of the
players' workers. There are four different shapes and six different colours
available for players to choose from.

Created by: Carissa Khong, 33111065
Date last updated: 03/05/2025

"""

import tkinter as tk
from .colours import colours as c

class PlayerShape():
    
    """
    When a new instance of PlayerShape is instantiated, the window, assignment
    variable and canvas (if there is one) are passed in. 
    """
    def __init__(self, window, play_shape, canvas = None):
        self.window = window
        if canvas is None:
            self._canvas = tk.Canvas(window, height = 50, width = 50)
        self._play_shape = play_shape
        self._shape_selec = None
        self._colour_selec = None
        self._ok_gen = False

        #Check if play_shape has been assigned yet. If not, call 
        #_create_dropdowns().
        if len(play_shape) == 0:
            self._create_dropdowns()

    """
    _create_dropdowns() is a private method used to create the appropriate
    menus for the colour and shape, providing the player with their options.
    """
    def _create_dropdowns(self):
        _colour_options = ["blue", "green", "pink", "purple", "red", "yellow"]
        _shape_options = ["cross", "oval", "semicircle", "triangle"]

        _menu_colour = tk.StringVar(self.window)
        _menu_colour.set("Select player colour:")

        _menu_shape = tk.StringVar(self.window)
        _menu_shape.set("Select player shape:")

        #Create Colour Dropdown menu
        _drop_col = tk.OptionMenu(self.window, _menu_colour, *_colour_options, command = self._callback_colour)
        _drop_col.grid(row=1, column = 0)

        #Create Shape Dropdown menu
        _drop_sha = tk.OptionMenu(self.window, _menu_shape, *_shape_options, command = self._callback_shape)
        _drop_sha.grid(row = 2, column = 0)
    
    """
    _btn_ok_clicked is a private method, which adds the player's chosen shape
    to the assignment variable, before annihilating the current window.
    """
    def _btn_ok_clicked(self):
        self._play_shape.append((self._shape_selec, self._colour_selec))
        self.window.destroy()

    """
    Given the colour selection, if a shape is also selected, create the image.
    """
    def _callback_colour(self, selection):
        self._colour_selec = selection
        if self._shape_selec is not None:
            self._generate_image()

    """
    Given the shape selection, if a colour is also selected, create the image.
    """
    def _callback_shape(self, selection):
        self._shape_selec = selection
        if self._colour_selec is not None:
            self._generate_image()
    
    """
    _generate_image() clears the canvas if necessary, then it uses the previous
    selections to call the appropriate shape to be created. After this, if an
    'Ok' button has not been created, it should be created."""
    def _generate_image(self):
        self._canvas.delete('all')

        #Check which shape is to be generated.
        if self._shape_selec == "triangle":
            self._triangle(self._colour_selec)
        elif self._shape_selec == "oval":
            self._oval(self._colour_selec)
        elif self._shape_selec == "cross":
            self._cross(self._colour_selec)
        else:
            self._semicircle(self._colour_selec)
        
        if self._ok_gen is False:
            #Create 'Ok' Button to lock in choice.
            btnOk = tk.Button(self.window, text="Ok", command=self._btn_ok_clicked)
            btnOk.grid(row = 4, column = 0, pady = (0, 0))
            self._ok_gen = True

    """
    _triangle() creates a triangle, in the given colour, onto a canvas. If
    there is a canvas given, use that canvas, otherwise, use the canvas in the
    window the shape uses.
    """
    def _triangle(self, col, canvas = None):
        points = [5, 35, 18, 10, 31, 35]
        if canvas is None:
            can = self._canvas
        else:
            can = canvas
        can.create_polygon(points, outline = "black", fill = c.PLAYER_COLOUR_OPTIONS[col], width =2)
        can.place(relx=0.5, rely=0.65, anchor="center")
    
    """_oval() creates an oval, in the given colour, onto a canvas."""
    def _oval(self, col, canvas = None):
        if canvas is None:
            can = self._canvas
        else:
            can = canvas
        can.create_oval(5, 10, 35, 28, outline = "black", fill = c.PLAYER_COLOUR_OPTIONS[col], width = 2)
        can.place(relx=0.5, rely=0.65, anchor="center")
    
    """
    _cross() creates a cross, filled with the given colour, onto a canvas.
    """
    def _cross(self, col, canvas = None):
        points = [5, 20, 15, 20, 15, 10, 25, 10, 25, 20, 35, 20, 35, 30, 25, 30, 25, 40, 15, 40, 15, 30, 5, 30]
        if canvas is None:
            can = self._canvas
        else:
            can = canvas
        can.create_polygon(points, outline="black", fill = c.PLAYER_COLOUR_OPTIONS[col], width = 2)
        can.place(relx=0.5, rely=0.65, anchor="center")

    """_semicircle() creates a semicircle, filling it with the given colour,
    using a canvas."""
    def _semicircle(self, col, canvas = None):
        if canvas is None:
            can = self._canvas
        else:
            can = canvas
        can.create_arc(5, 10, 35, 44, extent = 180, outline = "black", fill = c.PLAYER_COLOUR_OPTIONS[col], width = 2)
        can.place(relx=0.5, rely=0.65, anchor="center")

    """
    create_shape() is called by another class, creating the appropriate shape
    onto the canvas that is given.
    """
    def create_shape(self, canvas):
        if self._play_shape[0] == "triangle":
            self._triangle(self._play_shape[1], canvas)
        elif self._play_shape[0] == "oval":
            self._oval(self._play_shape[1], canvas)
        elif self._play_shape[0] == "cross":
            self._cross(self._play_shape[1], canvas)
        else:
            self._semicircle(self._play_shape[1], canvas)