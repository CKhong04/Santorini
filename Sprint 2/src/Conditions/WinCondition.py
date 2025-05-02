"""
WinCondition checks whether a worker is in a situation where they would win the
game or not. Only one method is included in the class, checking whether the
worker is on a coordinate with a tower of length three, in which case, they
will have won the game. Then, return the number of the player who has won.

Created by: Carissa Khong, 33111065
Date last updated: 30/04/2025
"""

import Worker

class WinCondition:
    def __init__(self, player_num):
        self.player_num = player_num

    """A method to check whether the worker has won the game or not. """
    def check_win(self, worker: Worker):
        coord = worker.get_coordinate()
        #Check if there is a tower on the coordinate
        if coord.get_tower_occupied():
            tower = coord.get_tower()
            #Check if the tower has three blocks. This is the win condition.
            if len(tower.get_block_list()) == 3:
                return self.player_num
        #Win condition not satisfied, therefore return False
        return False