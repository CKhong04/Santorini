"""
The Timer class is a class which holds the logic to keep the timers for both
players going.

Created by: Carissa Khong, 33111065
Date last updated: 19/05/2025
"""

import tkinter as tk
from tkinter import messagebox

class Timer():

    def __init__(self, window, lbl_array, var, game):
        self._main_window = window
        self._curr_player = 1
        self._ok_gen = True
        self._var = var
        self._game = game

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

    """
    _callback_time() is called when a player picks the amount of time each
    player gets to start with. It stores this selection in an array with all
    player's remaining time. Then, it creates a button to close the choosing
    window.
    """
    def _callback_time(self, selection):
        #Selection is in seconds, we want it in minutes, therefore, multiply this by 60.
        self._time_left_array = [selection * 60] * len(self._lbl_array)
        if self._ok_gen:
            btn_ok = tk.Button(self._window, text="Ok", command = self._btn_ok_clicked)
            btn_ok.pack()
            self._ok_gen = False

    """
    _btn_ok_clicked() is called when a player clicks the 'Ok' button. It
    changes a value, allowing a start button to be generated in SantoriniGame,
    before destroying the choosing window.
    """
    def _btn_ok_clicked(self):
        #Change the value of the variable
        self._var.set(1)
        self._window.destroy()

    """
    start_timer() is called externally, to begin the countdown. It adds text to
    each of the timer labels, before calling update_timer.
    """
    def start_timer(self):
        for i in range(len(self._lbl_array)):
            self._lbl_array[i].configure(text=f"Player {i + 1} has {self._time_left_array[0]//60} minutes left")
        #Call the update timer method, which recursively calls itself.
        self._update_timer()
    
    """
    _update_timer() is a private helper function, which updates the value of
    the current player's timer, decrementing it by one second. If that player
    still has time left, it calls itself after another second has passed.
    """
    def _update_timer(self):
        time_left = self._time_left_array[self._curr_player]
        #Check that the current player still has time left on their timer.
        if self._time_left_array[self._curr_player] >= 0:
            self._time_left_array[self._curr_player] -= 1
            self._lbl_array[self._curr_player].configure(text=f"Player {self._curr_player+1} has {time_left//60} minutes, {time_left%60} seconds left!")

            #Call the function again in 1000 ms (1 second)
            self._main_window.after(1000, self._update_timer)
        else:
            messagebox.showinfo(f"Player {self._curr_player + 1} Loses!", f"Player {self._curr_player + 1} has lost the game!")
            self._game.change_game_status((self._curr_player, "Lose"))
    
    """change_player() is called externally, to change the current player."""
    def change_player(self):
        #Change current player
        if self._curr_player + 1 == len(self._lbl_array):
            self._curr_player = 0
        else:
            self._curr_player += 1