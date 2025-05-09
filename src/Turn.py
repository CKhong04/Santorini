"""
Turn is a class which represents each player's turn within the Santorini game.
It allows players the ability to move and build, as well as use their god ability.

Created by: Chaitsee Mankad, 33110301
Updated by: De-arne Baker, 33106797 and Carissa Khong, 33111065
Date last updated: 09/05/2025

"""

import tkinter as tk
from tkinter import messagebox

from Conditions import LoseCondition as lc
from Conditions import WinCondition as wc

from Behaviour import Build as b 
from Behaviour import Move as m

class Turn:
    
    def __init__(self, window, player, game_board, wait_var: tk.IntVar):
        
        self._valid_coordinates = [] # ahhh is this for which it can be built or moved to???
        self._selected_coordinate = None # type Coordinate
        self._selected_worker = None
        self._curr_coordinate = None
        self._player = player
        self._window = window
        self._game_board = game_board
        self._waiting = wait_var
        self._previous_coord = None
        self._previous_build_coord = None

    """
    _check_power() is a private method that creates a message box for the Player to decide if they want to activate their God power for this Turn.
    It stores annd returns this value as a boolean
    """
    def _check_power(self, player):
        return messagebox.askyesno(title=f"Use Player {player+1}'s God Card: \n", message=f"Would you like to use your god card {self._player.get_god_card().god_name} power on this turn? ")
       
    """
    select_worker() checks if the player has selected a worker to move.
    """
    def select_worker(self):
        self._selected_worker = None
        
        # check if the coordinate has a worker on it
        if not self._curr_coordinate.get_worker_occupied():
            messagebox.showinfo("No worker selected", "Please select a worker to move")
            return
       
        for worker in self._player.get_workers():
            if worker.get_coordinate() == self._curr_coordinate:
                self._selected_worker = worker
        if self._selected_worker is None:
            messagebox.showinfo("Select own worker", "Please select your own worker to move.")

    """
    player_turn() is the main method that implements the player's turn.
    """
    def player_turn(self, label):
         # check if the players workers can move (ie. lose condition)
        self._label = label

            #Functionality to move within the game.
        while True:
            game_lost = lc.LoseCondition(self._player.get_player_num()).check_lose(self._player.get_workers())
    
            # game lost - no valid moves
            if game_lost == self._player.get_player_num():
                messagebox.showinfo(f"Player {self._player.get_player_num() + 1} Loses!", f"Player {self._player.get_player_num()+1} has lost the game!")
                return (self._player.get_player_num(), "Lose")
            
            move = self.player_move("Please choose a worker to move.")
            #player_move will have returned None if the validation was not
            #successful. Then, the player should be prompted to move again.
            if move is not None:
                break
        
        # if god card move ability is activated
        if self._player.get_god_card().use_power() == "Move":
            if self._check_power(self._player.get_player_num()): 
                while True:
                    move = self.player_move("God Ability Used: Please choose a worker to move")  
                    if move is not None:
                        break

        game_won = wc.WinCondition(self._player.get_player_num()).check_win(self._selected_worker)
        # game won - player reached third level of tower
        if game_won == self._player.get_player_num():
            return (self._player.get_player_num(), "Win!")
        
        # functionality to build in the game
        self.player_build("Please choose somewhere to build.")
        self._previous_build_coord = self._game_board.get_selected_coordinate()
        
        # if god card build ability is activated
        if self._player.get_god_card().use_power() == "Build":
            if self._check_power(self._player.get_player_num()): 
                self.player_build("God Ability Activated: Please choose somewhere to build.")
                    

    def player_build(self, msg):
        while True:
            self._label.configure(text=msg)
            self._window.wait_variable(self._waiting)
            self._curr_coordinate = self._game_board.get_selected_coordinate()
            
            build = b.Build(self._window, self._label, self._game_board, self._waiting, self._selected_worker,self._curr_coordinate,self._previous_build_coord).behaviour()
            #Build will have returned None if the validation was not
            #successful. Then, the player should be prompted to build again.
            if build is not None:
                break

    def player_move(self, msg):
        self._label.configure(text=msg)
        #Only continue beyond the following line after the value of
        # _waiting has changed, which occurs when a player clicks a
        # button in the game board grid..
        self._window.wait_variable(self._waiting)

        self._curr_coordinate = self._game_board.get_selected_coordinate()
        self._previous_coord = self._game_board.get_selected_coordinate()
        self.select_worker()
        
        return m.Move(self._window, self._label, self._game_board, self._waiting, self._selected_worker,self._curr_coordinate,self._previous_coord).behaviour()