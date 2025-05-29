"""
Class documentation

Created by: Carissa Khong, 33111065
Date last updated: 29/05/2025
"""

from .BuildAction import BuildAction

class TutorialBuildAction(BuildAction):

    def __init__(self, window, label, game_board, wait_var, player):
        super().__init__(window, label, game_board, wait_var, player)