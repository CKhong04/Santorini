import tkinter as tk
import colours as c

class PlayerShapes(tk.Frame):
    def __init__(self, window, list = None):
        self.window = window
        self.canvas = tk.Canvas(window, height = 50, width = 50)
        if list is not None:
            self.list = list
        self.shape_selec = None
        self.colour_selec = None
        self.ok_gen = False

        colourOptions = ["blue", "green", "pink", "purple", "red", "yellow"]
        shapeOptions = ["circle", "cross", "semicircle", "triangle"]

        menuColour = tk.StringVar(window)
        menuColour.set("Select player colour:")

        menuShape = tk.StringVar(window)
        menuShape.set("Select player shape:")

        if list is not None:
            #Create Colour Dropdown menu
            dropCol = tk.OptionMenu(self.window, menuColour, *colourOptions, command = self.callback_colour)
            dropCol.grid(row=1, column = 0)

            #Create Shape Dropdown menu
            drop_sha = tk.OptionMenu(self.window, menuShape, *shapeOptions, command = self.callback_shape)
            drop_sha.grid(row = 2, column = 0)
    
    def btn_ok_clicked(self):
        self.list.append((self.shape_selec, self.colour_selec))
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
        elif self.shape_selec == "circle":
            self.circle(self.colour_selec)
        elif self.shape_selec == "cross":
            self.cross(self.colour_selec)
        else:
            self.semicircle(self.colour_selec)
        
        if self.ok_gen is False:
            #Create 'Ok' Button to lock in choice.
            btnOk = tk.Button(self.window, text="Ok", command=self.btn_ok_clicked)
            btnOk.grid(row = 4, column = 0, pady = (0, 0))

    def triangle(self, col, canvas = None):
        points = [20, 40, 35, 10, 50, 40]
        if canvas is None:
            can = self.canvas
        else:
            can = canvas
        can.create_polygon(points, outline = "black", fill = c.PLAYER_COLOUR_OPTIONS[col], width =2)
        can.grid(row = 3, column = 0)
    
    def circle(self, col, canvas = None):
        if canvas is None:
            can = self.canvas
        else:
            can = canvas
        can.create_oval(20, 20, 50, 50, outline = "black", fill = c.PLAYER_COLOUR_OPTIONS[col], width = 2)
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
        if other.playShape[playNum][0] == "triangle":
            self.triangle(other.playShape[playNum][1], canvas)
        elif other.playShape[playNum][0] == "circle":
            self.circle(other.playShape[playNum][1], canvas)
        elif other.playShape[playNum][0] == "cross":
            self.cross(other.playShape[playNum][1], canvas)
        else:
            self.semicircle(other.playShape[playNum][1], canvas)