"""
<<Class description>>

Created by: 
Date last updated: 

"""

import tkinter as tk
from tkinter import messagebox
import PlayerShape as ps

class Player:
    
    def __init__(self, play_num):
        self.play_num = play_num
        self.__shape = None
        self.temp_shape = ""
        self.workers = []
        self.god_card = None

    def get_shape(self):
        return self.__shape
    
    def set_shape(self, window):
        shape_window = tk.Toplevel(window)
        shape_window.title(f"Player {self.play_num + 1}'s Shape Choice")
        shape_window.geometry("300x200")

        #Create label to tell player what to do
        labelInstr = tk.Label(shape_window, text = f"Player {self.play_num + 1}, please choose a shape and colour:")
        labelInstr.grid(pady = (10, 0), padx = (20, 0))
        ps.PlayerShape(shape_window, self.temp_shape)
        self.__shape = self.temp_shape

    def get_number(self):
        return self.play_num
    
    def get_workers(self):
        return self.workers
    
    def get_god_card(self):
        return self.god_card
    
    def set_god_card(self, god_card):
        self.god_card = god_card