"""
LoseCondition includes logic to check whether a player has lost the game,
checking whether all workers have no valid moves they could take. If this is
the case, the player's number should be returned, which will cause the game to
end. Otherwise, it should return False.

Created by: Carissa Khong, 33111065
Date last updated: 03/05/2025
"""

class LoseCondition:
    def __init__(self, player_num):
        self.player_num = player_num
    
    """
    check_lose() works through a list of the player's workers. If none of the
    player's workers have a valid move, they are deemed to have lost.
    """
    def check_lose(self, workers: list):
        for worker in workers:
            #If the list of valid moves is not empty, the player has not lost.
            if len(worker.get_valid_moves()) > 0:
                return None
            elif len(worker.get_valid_builds()) > 0:
                return None
        #If the early exit condition is not satisfied, the player has lost.
        return self.player_num