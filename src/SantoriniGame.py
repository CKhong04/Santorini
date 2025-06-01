"""
SantoriniGame is a class through which the entire game is created.
It includes methods to create the game board and the beginning logic of the
game. The run() method is also included to govern gameplay.

Created by: Carissa Khong, 33111065
Updated by: De-Arne Baker, 33106797, Chaitsee Mankad, 33110301
Date last updated: 01/06/2025

"""

import tkinter as tk
from tkinter import messagebox
import random as r
from tkmacosx import Radiobutton

import GameBoard as gb
from GodCards import Artemis as a, Demeter as d, Triton as t
import Player as p
import random as r
import Worker as w
import Aesthetics.colours as c
import Extensions.Timer as Timer
import Extensions.Tutorial as Tutorial

class SantoriniGame():
    def __init__(self):
        #Default values for variables are given below. For extension, these may
        # be defined through user input.
        self._num_players = 2
        self._list_gods = [ a.Artemis(), d.Demeter(), t.Triton()]
        self._used_gods = []
        self._players = []
        self._counter = 0
        self._num_workers = 2
        self._coordinates_used = []
        self._board = None
        self._timer = None
        self._tute = None
        self._chosen = False

        #Create the window for the game to be played in.
        self.window = tk.Tk()
        self.window.title("Santorini")
        self.window.geometry('600x700')
        
        self.waiting = tk.IntVar(self.window)
        self._board_size = tk.IntVar(self.window, name = "board_size", value = 5)
        #Create the game board
        self._create_board(self.window, self.waiting)

        #Create label to tell players what to do
        self.lbl_game_information = tk.Label(self.window, text = "Welcome to Santorini", height= 2, font=c.HEADING_FONT)
        self.lbl_game_information.grid(row = 0, column = 0, columnspan = self._board_size.get())

        #Create label to give additional information to players
        self.lbl_turn_info = tk.Label(self.window, text = "", font = c.BODY_FONT)
        self.lbl_turn_info.grid(row = 1, column = 0, columnspan=self._board_size.get())

        #Pick which mode to play in.
        self._select_mode()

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
            self.btn_workers_place.grid(row=self._board_size.get() + 2, column = 0, columnspan = self._board_size.get())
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
        self._board = gb.GameBoard(self._board_size.get(), window, wait)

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
                    i = r.randint(0, self._board_size.get()-1)
                    j = r.randint(0, self._board_size.get()-1)
                    if (i, j) in self._coordinates_used:
                        pass
                    else:
                        break
                #Once found, append them so they can be checked against.
                self._coordinates_used.append((i, j))
                board = self._board.get_all_coordinates()
                canvas = tk.Canvas(board[i][j].get_button(), width = 40, height = 43, bg=c.EMPTY_SQUARE_COLOUR, highlightthickness=0)
                #Create a new worker, providing a canvas and coordinate.
                #Add the worker to the players' worker list.
                play_worker = w.Worker(self.window, self._board.get_coordinate(i, j), canvas, self._players[num].get_shape())
                self._players[num].workers.append(play_worker)

            #Call the method to assign a god card to each player.
            self._assign_god_card(num)
        #Destroy the 'place worker' button.
        self.btn_workers_place.destroy()
        #Only create a timer if in 'Normal' Mode.
        if self._tute is None:
            self.btn_timer = tk.Button(self.window, text="Click to choose play length.", command=self._choose_timer)
            self.btn_timer.grid(row=self._board_size.get() + 4, column = 0, columnspan = self._board_size.get())
        else:
            self.lbl_turn_info.configure(text=" ", font = c.BODY_FONT)
            self.btn_start_game = tk.Button(self.window, text="Click to start game!", command=self._run)
            self.btn_start_game.grid(row = self._board_size.get() + 4, column = 0, columnspan=self._board_size.get())

    """
    _select_mode() is used to generate some UI components allowing the players
    to pick which mode they want to play in: Normal or Tutorial modes.
    """
    def _select_mode(self):
        #Create radiobuttons for choosing game mode
        self._var_tute = tk.IntVar(self.window, name = "var_tute")
        _rad_btn_tute = Radiobutton(self.window, text="Tutorial Mode", value = 1, variable = self._var_tute, command = self._check_tute)
        _rad_btn_norm = Radiobutton(self.window, text = "Normal Mode", value = 0, variable = self._var_tute, command = self._check_tute)
        #Place the buttons on the UI
        _rad_btn_tute.grid(row = self._board_size.get() + 3, column = 0, columnspan = self._board_size.get()//2)
        _rad_btn_norm.grid(row = self._board_size.get() + 3, column = self._board_size.get()//2, columnspan = self._board_size.get()//2)      
        messagebox.showinfo("Selecting Mode", "Santorini can be played in Tutorial Mode (no timers or god abilities, with hints) and Normal Mode.\nNote: Swapping into Normal Mode during the game will not activate a timer but god abilities will be added.")
    
    """
    _check_tute() is called to toggle between the Tutorial and non-Tutorial
    modes of the game.
    """
    def _check_tute(self):
        if self._var_tute.get() == 1:
            self._tute = Tutorial.Tutorial(self.window)  
        elif self._tute is not None:
            self._tute = None
        #Execute if the initial selection of game mode has not occurred.
        if not self._chosen:
            #If in tutorial mode, have extra prompting.
            if self._var_tute.get() == 1:
                self.lbl_turn_info.configure(text="Each player picks their own shape and colour!\nRemember what you pick!", font = c.HINT_FONT)
            #Create buttons for creating player shapes
            self.btn_player_shape = tk.Button(self.window, text = "Click to choose workers' shape.", command=self._open_shape_window)
            self.btn_player_shape.grid(row = self._board_size.get() + 2 , column = 0, columnspan = self._board_size.get())

            #Create the players
            self._create_players()
            self._chosen = True


    """
    _choose_timer() is a private method, which creates an instance of the Timer
    class, to let play have a timer for each player. Then, it creates a new
    button to start the game.
    """   
    def _choose_timer(self):
        #Create an IntVar to be used
        var = tk.IntVar(self.window, 0)
        #Create labels to display the time left for each player
        self._timer_labels = []
        for i in range(self._num_players):
            lbl = tk.Label(self.window, font=c.BODY_FONT)
            self._timer_labels.append(lbl)
            lbl.grid(row=self._board_size.get() + 5 + i, column=0, columnspan=self._board_size.get())
        self._timer = Timer.Timer(self.window, self._timer_labels, var, self)

        #Do not proceed until var has changed.
        self.window.wait_variable(var)
        #Destroy timer button
        self.btn_timer.destroy()
        #Create a "start game" button.
        self.btn_start_game = tk.Button(self.window, text="Click to start game!", command=self._run)
        self.btn_start_game.grid(row = self._board_size.get() + 4, column = 0, columnspan=self._board_size.get())
        return True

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

    """Includes logic to run the entire game."""
    def _run(self):
        self.btn_start_game.destroy()
        if self._timer is not None:
            #Start the timer for the first player
            self._timer.start_timer()
        #Create 'quit' button
        self.btn_quit = tk.Button(self.window, text="Click to quit", command=self._quit)
        self.btn_quit.grid(row=self._board_size.get()+5, column = self._board_size.get()+2)
        while True:
            for player in self._players:
                if self._timer is not None:
                    self._timer.change_player()
                self.lbl_game_information.configure(text=f"It is Player {player.get_player_num() + 1}'s turn!")
                #Call player turn method, which creates necessary actions.
                status = player.turn(self.window, self.lbl_turn_info, self._board, self.waiting)
                #Check if the game has finished after the turn.
                self.change_game_status(status)
    """
    change_game_status() is a method, which only gets called when, on a turn, a
    player loses or wins. Then, the game is updated as appropriate.
    """
    def change_game_status(self, action):
        if action is not None and len(action) == 2:
            player_num = action[0]
            condition = action[1]
            #Where a player has lost the game, remove them from the list.
            if condition == "Lose":
                self._players.pop(player_num)
                #Only one player remains, celebrate them as a winner and exit the application.
                if len(self._players) == 1:
                    messagebox.showinfo(f"Player {self._players[0].get_player_num()+1} Wins!", f"Congratulations Player {self._players[0].get_player_num()+1}! You have won!")
                    self._quit()
            #A player has won the game, create appropriate message box and exit the application.
            else:
                messagebox.showinfo(f"Player {player_num+1} Wins!", f"Congratulations Player {player_num+1}! You have won!")
                self._quit()

    """
    A method that is called to exit the game and close the game window.
    Also displays a message box before exiting
    """
    def _quit(self):
        messagebox.showinfo("Bye!", "Thank you for playing Santorini!")
        self.window.withdraw()
        self.window.quit()

if __name__ == "__main__":
    SantoriniGame()