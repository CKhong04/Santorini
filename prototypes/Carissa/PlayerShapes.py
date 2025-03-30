import tkinter as tk
import colours as c

class PlayerShapes(tk.Frame):
    def __init__(self, window, playNum):
        self.window = window
        self.playNum = playNum
        self.canvas = tk.Canvas()

        colourOptions = ["purple", "red", "yellow", "green", "blue", "pink"]

        menu = tk.StringVar(window)
        menu.set("Select player colour")

        #Create Dropdown menu
        drop = tk.OptionMenu(self.window, menu, *colourOptions, command = self.callback)
        drop.pack()

        self.window.mainloop()

    def callback(self, selection):
        playNum = int(self.playNum)
        if playNum == 1:
            self.triangle(selection)
        elif playNum == 2:
            self.cross(selection)
        elif playNum == 3:
            self.circle(selection)
        elif playNum == 4:
            self.semicircle(selection)

    def triangle(self, col):
        points = [5, 35, 20, 5, 35, 35]
        self.canvas.create_polygon(points, outline = "black", fill = c.PLAYER_COLOUR_OPTIONS[col], width =2)
        self.canvas.pack()
    
    def circle(self, col):
        self.canvas.create_oval(5, 5, 35, 35, outline = "black", fill = c.PLAYER_COLOUR_OPTIONS[col], width = 2)
        self.canvas.pack()
    
    def cross(self, col):
        points = [5, 15, 15, 15, 15, 5, 25, 5, 25, 15, 35, 15, 35, 25, 25, 25, 25, 35, 15, 35, 15, 25, 5, 25]
        self.canvas.create_polygon(points, outline="black", fill = c.PLAYER_COLOUR_OPTIONS[col], width = 2)
        self.canvas.pack()

    def semicircle(self, col):
        self.canvas.create_arc(5, 14, 35, 44, extent = 180, outline = "black", fill = c.PLAYER_COLOUR_OPTIONS[col], width = 2)
        self.canvas.pack()

window = tk.Tk()
window.geometry("715x250")
PlayerShapes(window, 1)