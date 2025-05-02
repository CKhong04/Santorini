"""
<<Class description>>

Created by: Chaitsee Mankad, 33110301
Date last updated: 30/02/2025

"""

import tkinter as tk
from tkinter import messagebox

import Coordinate
import Player
import GameBoard
import Behaviour.Build as b
import WinCondition as wc
import LoseCondition as lc

class Turn:
    
    def __init__(self, window, player: Player, board: GameBoard, power_status: bool):
        
        # self.__two_move = False # Strategy Design Pattern
        # self.__two_build = False
        self._valid_coordinates = []
        self.selected_coordinate = 0 # type Coordinate?
        self._player = player
        # self._canvas = canvas
        self._board = board
        self._power_status = power_status
        # message box if player wants to use god card

    def select_worker(self):
        return self.selected_worker

    def select_coordinate(self):
        self.selected_coordinate = self._board.get_selected_coordinate()
        return self.selected_coordinate

    def build(self):
        # call build class
        b.Build(self.selected_coordinate, self._player, self._board)
        # check if god card activated 
        if self._power_status == False:
            b.Build(self.selected_coordinate, self._player, self._board)
        # call win condition after moving

        # win_cond = wc.WinCondition(self._player.get_number()).check_win()
        # lose_cond = lc.LoseCondition(self._player.get_number()).check_lose()
        # if win_cond != False and lose_cond != False:
        #     messagebox.showinfo(title=f"Player {win_cond} Wins!", message=f"Player {win_cond} Wins!")

    def get_valid_moves(self):
        self.selected_worker