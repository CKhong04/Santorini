"""
Class documentation

Some of the ideas for achievements are taken from:
    https://www.exophase.com/game/santorini-board-game-android/achievements/.
Microsoft Co-Pilot (https://copilot.cloud.microsoft) was used to generate some
of the ideas for possible achievements. 

Created by: Carissa Khong, 33111065
Date last updated: 29/05/2025
"""

import tkinter as tk
from tkmacosx import Marquee as M
import Timer as T

class Achievement():
    def __init__(self, window):
        self._window = window
        self._poss_achieve_desc = {
            "Speed Demon": "Finish a game using the one minute timer.",
            "Speedy Gonzales": "Finish a game using the three minute timer.",
            "Architect's Apprentice": "Build a complete tower (3 levels and a dome) within a game.",
            "Sky Architect": "Build 8 complete towers (with domes) within a game.",
            "No Power, No Problem": "Finish a game without using any god powers.",
            "Triton Wave Rider": "Move along the perimeter 3 times in a single turn.",
            "Triton Tide Turner": "Win a game reaching level 3 having just chained perimeter moves.",
            "Demeter Harvest Queen": "Build twice on two different level 2 towers in one turn.",
            "Demeter Builder's Rhythm": "Build 10 times in 5 turns using Demeter's power",
            "Artemis Climber": "Move from level 1 to level 3 within a single turn.",
            "Artemis Huntress' Path": "Win a game by reaching level 3 using Artemis' second move."
        }