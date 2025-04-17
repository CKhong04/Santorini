"""
SantoriniGame is a class through which the entire game is created.
It includes methods to create the game board and the beginning logic of the
game. The run() method is also included to govern gameplay.

Created by: Carissa Khong, 33111065
Updated by: 
Date last updated: 17/04/2025

"""

import tkinter as tk
from tkinter import messagebox
import random as r

import GameBoard as gb
from GodCards import Artemis as a, Demeter as d
import Player as p


class SantoriniGame:
    def __init__(self):
        #Default values for variables are given below. For extension, these may
        # be defined through user input.
        self.__num_players = 2
        self.__board_size = 5
        self.__list_gods = [a.Artemis(), d.Demeter()]
        self.__used_gods = []

        #Create the window for the game to be played in.
        self.window = tk.Tk()
        self.window.title = "Santorini"
        self.window.geometry('800x600')

        #Create the game board
        self.__create_board()
        for _ in self.__num_players:
            player = p.Player()
            self.__place_workers(player)
            self.__assign_god_card(player)
        
        self.window.__main_loop()

    def __create_board(self, window):
        gb.GameBoard(self.__board_size)

    def __place_workers(self, player):
        workers = player.get_workers()
        for worker in workers:
            pass #Place on board

    """
    __assign_god_card() is a private method, used to randomly assign each
    player a god card. It includes logic to check that the god card is not
    already being used by another player first.
    """
    def __assign_god_card(self, player):
        while True:
            rand_num = r.randint(0, len(self.__list_gods) - 1)
            if rand_num in self.__used_gods:
                pass
            else:
                self.__used_gods.append(rand_num)
                player.set_god_card(self.__list_gods[rand_num])

    """Includes logic to run the entire game."""
    def __run(self):
        pass