"""
SantoriniGame is a class through which the entire game is created.
It includes methods to create the game board and the beginning logic of the
game. The run() method is also included to govern gameplay.

Created by: Carissa Khong, 33111065
Updated by: 
Date last updated: 27/04/2025

"""

import tkinter as tk
from tkinter import messagebox
import random as r

import GameBoard as gb
from GodCards import Artemis as a, Demeter as d
import Player as p
import random as r
import Worker as w
import colours as c

class SantoriniGame:
    def __init__(self):
        #Default values for variables are given below. For extension, these may
        # be defined through user input.
        self.__num_players = 2
        self.__board_size = 5
        self.__list_gods = [a.Artemis(), d.Demeter()]
        self.__used_gods = []
        self.__players = []
        self.__counter = 0
        self.__num_workers = 2
        self.__coordinates_used = []
        self.__board = None

        #Create the window for the game to be played in.
        self.window = tk.Tk()
        self.window.title("Santorini")
        self.window.geometry('800x600')

        #Create the game board
        self.__create_board(self.window)

        #Create buttons for creating player shapes
        self.btn_player_shape = tk.Button(self.window, text = "Click to choose workers' shape.", command=self.__open_shape_window)
        self.btn_player_shape.grid(row = self.__board_size + 2, column = self.__board_size+1)

        #Create the players
        self.__create_players()

        self.window.mainloop()

    def __create_players(self):
        for play in range(self.__num_players):
            self.__players.append(p.Player(play))

    def __open_shape_window(self):
        #Check if all players have selected their worker shape. If yes, return immediately.
        if self.__counter  == self.__num_players and len(self.__players[self.__counter - 1].get_shape()) != 0:
            self.btn_player_shape.destroy()
            self.btn_workers_place = tk.Button(self.window, text = "Click to place workers.", command = self.__place_workers)
            self.btn_workers_place.grid(row=self.__board_size + 2, column = self.__board_size+1)
            return

        #Check if the player before (if there is one) has successfully chosen a shape.
        #If yes, increment counter, otherwise, do not.
        if self.__counter == 1 and len(self.__players[0].get_shape()) == 0:
            pass
        elif self.__counter > 0 and len(self.__players[self.__counter - 1].get_shape()) == 0:
            pass
        else:
            self.__counter += 1
        
        #Call the set_shape() formula of the Player class.
        self.__players[self.__counter-1].set_shape(self.window)

    def __create_board(self, window):
        self.__board = gb.GameBoard(self.__board_size, window)

    def __place_workers(self):
        for num in range(self.__num_players):
            for _ in range(self.__num_workers):
                while True:
                    i = r.randint(0, self.__board_size-1)
                    j = r.randint(0, self.__board_size-1)
                    if (i, j) in self.__coordinates_used:
                        pass
                    else:
                        break
                self.__coordinates_used.append((i, j))
                board = self.__board.get_all_coordinates()
                canvas = tk.Canvas(board[i][j].get_button(), width = 60, height = 60, bg=c.EMPTY_SQUARE_COLOUR)
                play_worker = w.Worker(self.window, self.__board.get_coordinate(i, j), canvas, self.__players[num].get_shape())
                self.__players[num].workers.append(play_worker)

            #Call the method to assign a god card to each player.
            self.__assign_god_card(num)
            print()
        
        #Destroy the 'place worker' button.
        self.btn_workers_place.destroy()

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
                self.__players[player].set_god_card(self.__list_gods[rand_num])
                messagebox.showinfo(title=f"Player {player+1}'s god Card Info", message=f"Player {player+1} has been assigned {self.__players[player].get_god_card().god_name}, whose power is:\n\n {self.__players[player].get_god_card().get_power_description()}")
                break

    """Includes logic to run the entire game."""
    def __run(self):
        pass

if __name__ == "__main__":
    SantoriniGame()