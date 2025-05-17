"""
The Timer class is a class which holds the logic to keep the timers for both
players going.

Created by: Carissa Khong, 33111065
Date last updated: 17/05/2025
"""

import tkinter as tk
from tkinter import messagebox

class Timer():

    def __init__(self, window, lbl_array, size):
        self._main_window = window
        self._size = size
        self._curr_player = 1
        self._ok_gen = True

        #Create a Toplevel widget
        self._window = tk.Toplevel(window)
        self._window.title("Choose Timer Length")
        self._window.geometry("350x200")

        #Save labels to use later.
        self._lbl_array = lbl_array

        #Create the dropdown menu to choose the length of the game.
        lbl_choose_info = tk.Label(self._window, text="Please choose the length of time each player gets.", height=2)
        lbl_choose_info.pack()

        time_options = [1, 3, 5, 10, 15]
        menu_time = tk.StringVar(self._window, "Number of minutes:")
        drop_time = tk.OptionMenu(self._window, menu_time, *time_options, command = self._callback_time)
        drop_time.pack()

    def _callback_time(self, selection):
        #Selection is in seconds, we want it in minutes, therefore, multiply this by 60.
        self._time_left_array = [selection * 60] * len(self._lbl_array)
        if self._ok_gen:
            btn_ok = tk.Button(self._window, text="Ok", command = self._btn_ok_clicked)
            btn_ok.pack()
            self._ok_gen = False

    def _btn_ok_clicked(self):
        self._window.destroy()

    def start_timer(self):
        #Add timer labels in the UI
        for i in range(len(self._lbl_array)):
            time_left = self._time_left_array[i]
            self._lbl_array[i].configure(text=f"Player {i+1} has {time_left//60} minutes, {time_left%60} seconds left!")
            self._lbl_array[i].grid(row=self._size+5+i, column = 0, columnspan = self._size)
        
        self._update_timer()
    
    def _update_timer(self):
        time_left = self._time_left_array[self._curr_player]
        #Check that the current player still has time left on their timer.
        if self._time_left_array[0] > 0:
            self._time_left_array[self._curr_player] -= 1
            self._lbl_array[self._curr_player].configure(text=f"Player {self._curr_player+1} has {time_left//60} minutes, {time_left%60} seconds left!")

            #Call the function again in 1000 ms (1 second)
            self._main_window.after(1000, self._update_timer)
        else:
            messagebox.showinfo(f"Player {self._curr_player+1} Loses!", f"Player {self._curr_player+1} has lost the game!")
            return (self._curr_player() + 1, "Lose")
        
    def change_player(self):
        #Change current player
        if self._curr_player + 1 == len(self._lbl_array):
            self._curr_player = 0
        else:
            self._curr_player += 1