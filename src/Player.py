"""
Player is a class which represents each player in Santorini. It keeps track of
its own workers, its god card (if it has one), its player number and shape.

It also includes methods for the player to undertake its relevant actions, like
moving and building.

Created by: Carissa Khong, 33111065
Date last updated: 14/05/2025

"""

import tkinter as tk
from tkinter import messagebox
from Aesthetics import PlayerShape as ps
from Actions import MoveAction as m, BuildAction as b, TritonMoveAction as tm

class Player:
    
    def __init__(self, play_num):
        self.play_num = play_num
        self._shape = []
        self.workers = []
        self.god_card = None

    """get_shape() returns the shape the player has chosen."""
    def get_shape(self):
        if len(self._shape)>0:
            return self._shape[0]
        return self._shape
    
    """
    set_shape() is used to let the player set their shape. It creates a new
    window, where the player can choose their shape.
    """
    def set_shape(self, window):
        shape_window = tk.Toplevel(window)
        shape_window.title(f"Player {self.play_num + 1}'s Shape Choice")
        shape_window.geometry("300x200")

        #Create label to tell player what to do
        labelInstr = tk.Label(shape_window, text = f"Player {self.play_num + 1}, please choose a shape and colour:")
        labelInstr.grid(pady = (10, 0), padx = (20, 0))
        ps.PlayerShape(shape_window, self._shape)

    """get_number() returns the player's player number."""
    def get_number(self):
        return self.play_num
    
    """get_workers() returns the player's worker list."""
    def get_workers(self):
        return self.workers
    
    """get_god_card() returns the player's god card."""
    def get_god_card(self):
        return self.god_card
    
    """
    set_god_card() allows the player to assign its god card to the given value.
    """
    def set_god_card(self, god_card):
        self.god_card = god_card

    """
    get_player_name() returns the player's number.
    """
    def get_player_num(self):
        return self.play_num
    
    """
    The turn() method creates all relevant actions for that player, always
    including at least one move and build action.
    """
    def turn(self, window, label, game_board, wait_var: tk.IntVar):
        move = self._move(window, label, game_board, wait_var)
        #Check if the game has finished. If so, return immediately
        if type(move) is tuple:
            return move
        #If the player has Artemis as their god card, give them the option to move again.
        if self.get_god_card().god_name == "Artemis" and self._check_use_power():
            move = self._move(window, label, game_board, wait_var)
            if type(move) is tuple:
                return move
        
        #Go to build part of the turn
        self._build(window, label, game_board, move, wait_var)
        #If the player has Demeter as their god card, give them the option to build again.
        if self.get_god_card().god_name == "Demeter" and self._check_use_power():
            self._build(window, label, game_board, move, wait_var)

    """
    _check_use_power() is a private method that creates a message box for the
    Player to decide if they want to activate their God power for this Turn.
    It stores and returns this value as a boolean.
    """
    def _check_use_power(self):
        return messagebox.askyesno(title=f"Use Player {self.get_player_num()+1}'s God Card: \n", message=f"Would you like to use your god card, {self.get_god_card().god_name}'s power on this turn?")
    
    """
    The _move() helper method creates the relevant Move action for the player.
    It uses a while loop to ensure the player does not move on until they have
    made a valid move.
    """
    def _move(self, window, label, game_board, wait_var: tk.IntVar):
        while True:
            if self.get_god_card().god_name == "Triton":
                move = tm.TritonMoveAction(window, label, game_board, wait_var, self).action()
            else:
                move = m.MoveAction(window, label, game_board, wait_var, self).action()
            if move is not None:
                return move
    
    """
    _build() is a private helper method which creates a build action, not
    returning from the function until a valid move has been made.
    """
    def _build(self, window, label, game_board, selected_worker, wait_var):
        while True:
            build = b.BuildAction(window, label, game_board, selected_worker, wait_var).action()
            if build is not None:
                break
