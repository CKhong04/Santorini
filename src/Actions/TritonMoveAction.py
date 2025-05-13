"""
Class documentation

Created by: Carissa Khong, 33111065
Last updated: 13/05/2025
"""

import tkinter as tk
from tkinter import messagebox
from .MoveAction import MoveAction

class TritonMoveAction(MoveAction):
    def __init__(self, window, label, game_board, wait_var):
        super().__init__(window, label, game_board, wait_var)

    def action(self):
        return super().action()
    
    def validation(self, coord=None):
        pass