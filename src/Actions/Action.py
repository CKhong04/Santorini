"""
Action is an abstract class, from which concrete action classes are
implemented. It includes two abstract methods, to be implemented by its
subclasses.

Created by: Carissa Khong, 33111065
Date last updated: 11/05/2025

"""

from abc import ABC, abstractmethod

class Action(ABC):

    @abstractmethod
    def action(self):
        pass

    @abstractmethod
    def validation(self):
        pass