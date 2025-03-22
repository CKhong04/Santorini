"""
This is a prototype developed using tkinter, using a YouTube tutorial found at:
https://www.youtube.com/watch?v=kvd6GQZASno

"""

import tkinter as tk
from tkinter import messagebox
import random


myNumber = random.randint(1, 10)
"""Functions to make the buttons callable"""

#For button 'Ok'
def btnOk_clicked():
    guess = int(spinNumber.get())
    if guess == myNumber:
        messagebox.showinfo(title = "Congratulations!", message =  "You have won!")
        gameWindow.destroy()
    elif guess < myNumber:
        messagebox.showinfo(title = "Sorry!", message = "My number is higher")
    else:
        messagebox.showinfo(title = "Sorry!", message = "My number is lower")

#For button 'Cancel'
def btnCancel_clicked():
    gameWindow.destroy()

#Create a window where play can occur

gameWindow = tk.Tk()
gameWindow.title("Prototype")

# Set window size

gameWindow.geometry('900x150')
# gameWindow.tk.call('tk', 'scaling', 3.0)

#Create a label
lbl = tk.Label(gameWindow, text = "Enter a number between 1 and 10: ")
lbl.grid(column=0, row=0)

#Use a spinbox to get the user's guess
defaultVal = 1
spinNumber = tk.Spinbox(gameWindow, from_ = 1, to = 10, textvariable = defaultVal)
spinNumber.grid(column=1, row=0)

#Create 'ok' button
btnOk = tk.Button(gameWindow, text = "Ok", command = btnOk_clicked)
btnOk.grid(column=0, row=2)

#Create 'Cancel' button
btnCancel = tk.Button(gameWindow, text = "Cancel", command = btnCancel_clicked)
btnCancel.grid(column=1, row=2)

gameWindow.mainloop()