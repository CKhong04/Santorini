"""
DemeterBuildAction is used by players holding the Demeter god card, extending
from the BuildAction class. It makes adaptations to the logic of the base class
as necessary. Logic for when the player chooses to use their ability and not
are both included.

Created by: Carissa Khong, 33111065
Date last updated: 22/05/2025
"""

from tkinter import messagebox
from .BuildAction import BuildAction

class DemeterBuildAction(BuildAction):
    def __init__(self, window, label, game_board, selected_worker, wait_var):
        super().__init__(window, label, game_board, selected_worker, wait_var)
        self._wait_var = wait_var
        self._build_count = 1
        self._old_coord = None
    
    """
    _check_god_card() implements the abstract method from BuildAction. The
    player is given an option to use a second turn if they would like one,
    saving the old coordinate so it is not built on again. 
    """
    def _check_god_card(self):
        if self._build_count == 1:
            #Check if player wants to use their power.
            use_power = messagebox.askyesno(title=f"Use God Card: \n", message=f"Would you like to use your god card, Demeter's power on this turn?")
            #Create an extra build if the player wants to use it.
            if use_power:
                self._build_count += 1
                #Save the first coordinate that was built on.
                self._old_coord = self._game_board.get_selected_coordinate()
                while True:
                    new_build = self.action()
                    if new_build is not None:
                        return new_build
                        
    """
    _check_extra_build() implements the abstract method in BuildAction,
    including logic to remove the coordinate which was initially built on,
    where this is the second build move. Then, it returns the (updated) list.
    """
    def _check_extra_build(self, neighbours):
        if self._build_count == 2:
            try:
                neighbours.remove(self._old_coord)
            #ValueError comes up if the item does not exist in the list. Therefore, pass.
            except ValueError:
                pass
        return neighbours