"""
SantoriniGame is a class through which the entire game is created.
It includes methods to create the game board and the beginning logic of the
game. The run() method is also included to govern gameplay.

Created by: Carissa Khong, 33111065
Updated by: Chaitsee Mankad, 33110301
Date last updated: 30/04/2025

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
        self._num_players = 2
        self._board_size = 5
        self._list_gods = [a.Artemis(), d.Demeter()]
        self._used_gods = []
        self._players = []
        self._counter = 0
        self._num_workers = 2
        self._coordinates_used = []
        self._board = None
        self.power_status = None

        #Create the window for the game to be played in.
        self.window = tk.Tk()
        self.window.title("Santorini")
        self.window.geometry('800x600')

        #Create the game board
        self._create_board(self.window)

        #Create buttons for creating player shapes
        self.btn_player_shape = tk.Button(self.window, text = "Click to choose workers' shape.", command=self._open_shape_window)
        self.btn_player_shape.grid(row = self._board_size + 2, column = self._board_size+1)

        #Create the players
        self._create_players()

        self.window.mainloop()

    def _create_players(self):
        for play in range(self._num_players):
            self._players.append(p.Player(play))

    def _open_shape_window(self):
        #Check if all players have selected their worker shape. If yes, return immediately.
        if self._counter  == self._num_players and len(self._players[self._counter - 1].get_shape()) != 0:
            self.btn_player_shape.destroy()
            self.btn_workers_place = tk.Button(self.window, text = "Click to place workers.", command = self._place_workers)
            self.btn_workers_place.grid(row=self._board_size + 2, column = self._board_size+1)
            return

        #Check if the player before (if there is one) has successfully chosen a shape.
        #If yes, increment counter, otherwise, do not.
        if self._counter == 1 and len(self._players[0].get_shape()) == 0:
            pass
        elif self._counter > 0 and len(self._players[self._counter - 1].get_shape()) == 0:
            pass
        else:
            self._counter += 1
        
        #Call the set_shape() formula of the Player class.
        self._players[self._counter-1].set_shape(self.window)

    def _create_board(self, window):
        self._board = gb.GameBoard(self._board_size, window)

    def _place_workers(self):
        for num in range(self._num_players):
            for _ in range(self._num_workers):
                while True:
                    i = r.randint(0, self._board_size-1)
                    j = r.randint(0, self._board_size-1)
                    if (i, j) in self._coordinates_used:
                        pass
                    else:
                        break
                self._coordinates_used.append((i, j))
                board = self._board.get_all_coordinates()
                canvas = tk.Canvas(board[i][j].get_button(), width = 60, height = 60, bg=c.EMPTY_SQUARE_COLOUR)
                play_worker = w.Worker(self.window, self._board.get_coordinate(i, j), canvas, self._players[num].get_shape(), self._board)
                self._players[num].workers.append(play_worker)

            #Call the method to assign a god card to each player.
            self._assign_god_card(num)
            print()
        
        #Destroy the 'place worker' button.
        self.btn_workers_place.destroy()

    """
    _assign_god_card() is a private method, used to randomly assign each
    player a god card. It includes logic to check that the god card is not
    already being used by another player first.
    """
    def _assign_god_card(self, player):
        if len(self._list_gods) == 0:
            return
        while True:
            rand_num = r.randint(0, len(self._list_gods) - 1)
            if rand_num in self._used_gods:
                pass
            else:
                self._used_gods.append(rand_num)
                self._players[player].set_god_card(self._list_gods[rand_num])
                messagebox.showinfo(title=f"Player {player+1}'s god Card Info", message=f"Player {player+1} has been assigned {self._players[player].get_god_card().god_name}, whose power is:\n\n {self._players[player].get_god_card().get_power_description()}")
                break

    def _check_power(self, player):
        self.power_status = messagebox.askyesno(title=f"Use Player {player+1}'s God Card: \n", message=f"Would you like to use your god card {self._players[player].get_god_card().god_name} power on this turn? ")
        return self.power_status

    """Includes logic to run the entire game."""
    def _run(self):
        pass

if __name__ == "__main__":
    SantoriniGame()