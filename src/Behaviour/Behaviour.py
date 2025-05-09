"""
Behaviour is an abstract class, from which concrete behaviour classes are
implemented. It includes two abstract methods, to be implemented by its
subclasses.

Created by: Carissa Khong, 33111065
Date last updated: 03/05/2025

"""

from abc import ABC, abstractmethod

class Behaviour(ABC):

    @abstractmethod
    def behaviour(self):
        pass

    @abstractmethod
    def validation(self):
        pass