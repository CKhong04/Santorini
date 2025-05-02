"""
SantoriniGame is a class through which the entire game is created.
It includes methods to create the game board and the beginning logic of the
game. The run() method is also included to govern gameplay.

Created by: Carissa Khong, 33111065
Updated by: De-Arne Baker, 33106797
Date last updated: 02/05/2025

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
import Turn as t

class SantoriniGame():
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
        self._first_turn = True
        self._power_status = False

        #Create the window for the game to be played in.
        self.window = tk.Tk()
        self.window.title("Santorini")
        self.window.geometry('600x600')
        
        self.waiting = tk.IntVar(self.window)
        #Create the game board
        self._create_board(self.window, self.waiting)

        #Create label to tell players what to do
        self.lbl_game_information = tk.Label(self.window, text = "Welcome to Santorini", height= 2, font=("Arial", 18, "bold"))
        self.lbl_game_information.grid(row = 0, column = 0, columnspan = self._board_size)

        #Create label to give additional information to players
        self.lbl_turn_info = tk.Label(self.window, text = "", font = ("Arial", 14))
        self.lbl_turn_info.grid(row = 1, column = 0, columnspan=self._board_size)

        #Create buttons for creating player shapes
        self.btn_player_shape = tk.Button(self.window, text = "Click to choose workers' shape.", command=self._open_shape_window)
        self.btn_player_shape.grid(row = self._board_size + 2 , column = 0, columnspan = self._board_size)

        #Create the players
        self._create_players()

        self.window.mainloop()


    """A private method to create the players for the game."""
    def _create_players(self):
        for play in range(self._num_players):
            self._players.append(p.Player(play))

    """
    _open_shape_window() is a private method to allow players to pick their
    shape, including validation for determining if they have already chosen
    their workers.
    """
    def _open_shape_window(self):
        #Check if all players have selected their worker shape. If yes, create
        # a place workers button and return.
        if self._counter  == self._num_players and len(self._players[self._counter - 1].get_shape()) != 0:
            self.btn_player_shape.destroy()
            self.btn_workers_place = tk.Button(self.window, text = "Click to place workers.", command = self._place_workers)
            self.btn_workers_place.grid(row=self._board_size + 3, column = 0, columnspan = self._board_size)
            return

        #Check if the player before (if there is one) has successfully chosen a
        #shape. If yes, increment counter, otherwise, do not.
        if self._counter == 1 and len(self._players[0].get_shape()) == 0:
            pass
        elif self._counter > 0 and len(self._players[self._counter - 1].get_shape()) == 0:
            pass
        else:
            self._counter += 1
        
        #Call the set_shape() formula of the Player class.
        self._players[self._counter-1].set_shape(self.window)

    """
    _create_board() is a private method to create the board, initialising a new
    instance of GameBoard.
    """
    def _create_board(self, window, wait):
        self._board = gb.GameBoard(self._board_size, window, wait)

    """
    _place_workers() is a private method, allowing the players' workers to be
    placed onto the board. If there is already a worker there, find a new spot.
    Continue until there is an empty coordinate to place the worker. 
    """
    def _place_workers(self):
        #For each player
        for num in range(self._num_players):
            #For each worker given to the players
            for _ in range(self._num_workers):
                #Until a suitable coordinate can be found, generate new
                #coordinates.
                while True:
                    i = r.randint(0, self._board_size-1)
                    j = r.randint(0, self._board_size-1)
                    if (i, j) in self._coordinates_used:
                        pass
                    else:
                        break
                #Once found, append them so they can be checked against.
                self._coordinates_used.append((i, j))
                board = self._board.get_all_coordinates()
                canvas = tk.Canvas(board[i][j].get_button(), width = 40, height = 55, bg=c.EMPTY_SQUARE_COLOUR, highlightthickness=0)
                #Create a new worker, providing a canvas and coordinate.
                #Add the worker to the players' worker list.
                play_worker = w.Worker(self.window, self._board.get_coordinate(i, j), canvas, self._players[num].get_shape())
                self._players[num].workers.append(play_worker)

            #Call the method to assign a god card to each player.
            self._assign_god_card(num)
        
        #Destroy the 'place worker' button.
        self.btn_workers_place.destroy()
        
        #Create a "start game" button.
        self.btn_start_game = tk.Button(self.window, text="Click to start game!", command=self._run)
        self.btn_start_game.grid(row = self._board_size + 3, column = 0, columnspan=self._board_size)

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
        if self._first_turn:
            self.btn_start_game.destroy()
            self._first_turn = False
            #Create 'quit' button
            self.btn_quit = tk.Button(self.window, text="Click to quit", command=self.quit)
            self.btn_quit.grid(row=self._board_size+4, column = self._board_size+2)
        while True:
            for player in self._players:
                self.lbl_game_information.configure(text=f"It is Player {player.get_player_num() + 1}'s turn!")
                self.lbl_turn_info.configure(text="Please choose a worker to move")
                turn = t.Turn(self.window, player, self._board, self._check_power,self.waiting,self.power_status)
                while True:
                    #Hold play until self.waiting's value changes: This is linked to the game board's buttons.
                    #self.window.wait_variable(self.waiting)
                    #After the player clicks a button, complete move logic
                    move = turn.move(self.lbl_turn_info)
                    #If the player does not click a coordinate where a worker exists, repeat.
                    if move is not None:
                        break
                
                if move is not None and len(move) == 2:
                    self._change_game_status(move)

                self.lbl_turn_info.configure(text="Please choose a coordinate to move to")


                
                build = turn.build()
                
    """
    _change_game_status() is a private method, which only gets called when,
    on a turn, a player loses or wins. Then, the game is updated as appropriate.
    """
    def _change_game_status(self, action):
        if action is not None and len(action) == 2:
            player_num = self.action[0]
            condition = self.action[1]
            #Where a player has lost the game, remove them from the list.
            if condition == "Lose":
                self._players.pop(player_num)
                #Only one player remains, celebrate them as a winner and exit the application.
                if len(self._players) == 1:
                    messagebox.showinfo(f"Player {self._players[0]+1} Wins!", f"Congratulations Player {self._players[0]+1}! You have won!")
                    exit
            #A player has won the game, create appropriate message box and exit the application.
            else:
                messagebox.showinfo(f"Player {player_num+1} Wins!", f"Congratulations Player {player_num+1}! You have won!")
                exit

    def quit(self):
        messagebox.showinfo("Bye!", "Thank you for playing Santorini!")
        self.window.destroy()

if __name__ == "__main__":
    SantoriniGame()