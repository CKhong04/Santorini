"""
An abstract class created to represent any and all god cards. Contains two
abstract methods to be implemented in all concrete god card classes.

Also contains the property of the god_name, also to be implemented in any
concrete classes.

Created by: Carissa Khong, 33111065
Date last updated: 26/04/2025

"""

from abc import ABC, abstractmethod

# ABSTRACT CLASS
class GodCard(ABC):
    @property
    @abstractmethod
    def god_name(self):
        pass
    
    @abstractmethod
    def use_power(self):
        pass

    @abstractmethod
    def get_power_description(self):
        pass
    