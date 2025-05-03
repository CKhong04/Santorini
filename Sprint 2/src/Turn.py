"""
Turn is a class which represents each player's turn within the Santorini game.
It allows players the ability to move and build, as well as use their god ability.

Created by: Chaitsee Mankad, 33110301
Updated by: De-arne Baker, 33106797 and Carissa Khong, 33111065
Date last updated: 03/05/2025

"""

import tkinter as tk
from tkinter import messagebox

from Conditions import LoseCondition as lc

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
        self._power_status = False
        self._waiting = wait_var

    def _check_power(self, player):
        self.power_status = messagebox.askyesno(title=f"Use Player {player+1}'s God Card: \n", message=f"Would you like to use your god card {self._players[player].get_god_card().god_name} power on this turn? ")
        return self.power_status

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

    
    def player_turn(self, label):
         # check if the players workers can move (ie. lose condition)
        self._label = label
        
        game_lost = lc.LoseCondition(self._player.get_player_num())
        
        # game lost - no valid moves
        if game_lost == self._player.get_player_num():
            messagebox.showinfo(f"Player {self._player.get_player_num() + 1} Loses!", f"Player {self._player.get_player_num()+1} has lost the game!")
            return (self._player.get_player_num(), "Lose")

                        # select worker to move
        
        # game continues
        else:
            #Functionality to move within the game.
            while True:
                self._label.configure(text="Please choose a worker to move")
                #Only continue beyond the following line after the value of
                # _waiting has changed, which occurs when a player clicks a
                # button in the game board grid..
                self._window.wait_variable(self._waiting)

                self._curr_coordinate = self._game_board.get_selected_coordinate()
                self.select_worker()
                
                move = m.Move(self._window, label, self._game_board, self._waiting, self._selected_worker,self._curr_coordinate).behaviour()
                #move will have returned None if the validation was not
                #successful. Then, the player should be prompted to move again.
                if move is not None:
                    break

    def build(self, label):
        # call build class

        b.Build(self._game_board, self._player(), )
        # check if god card activated 
        if self._power_status == True:
            b.Build(self._game_board, self._player())
        # call win condition after moving

        # win_cond = wc.WinCondition(self._player.get_number()).check_win()
        # lose_cond = lc.LoseCondition(self._player.get_number()).check_lose()
        # if win_cond != False and lose_cond != False:
        #     messagebox.showinfo(title=f"Player {win_cond} Wins!", message=f"Player {win_cond} Wins!")
    
 
    def get_valid_build(self):
        neighbours = self._curr_coordinate.get_neighbours(self._game_board.get_all_coordinates())
        temp = []
        for i in range(len(neighbours)):
            nb = neighbours[i]
            #If a worker is already on the coordinate, cannot move there
            if nb.get_worker_occupied():
                continue
            #Both the neighbour and current coordinate have towers on them
            elif nb.get_tower_occupied() and self._curr_coordinate.get_tower_occupied():
                #Check if the neighbouring tower is two or more levels above the current.
                    if len(nb.get_tower().get_block_list()) > len(self._curr_coordinate.get_tower().get_block_list() + 1):
                        continue
            #Only the neighbouring coordinate has a tower
            elif nb.get_tower_occupied():
                if len(nb.get_tower().get_block_list()) >= 2:
                    continue
            #Everything else can be appended
            else:
                temp.append(nb)
        self._selected_worker.set_valid_builds(temp)
        return temp