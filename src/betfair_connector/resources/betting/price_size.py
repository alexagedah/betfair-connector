"""
The price_size module contains the PriceSize class
"""
# Imports
# Standard Library
from typing import TypedDict 

class PriceSize(TypedDict):
    """
    Represents the price and size information of a bet.
    
    Attributes
    ----------
    price : float
        The price at which the bet is placed.
    size : float
        The size of the bet in terms of monetary value.
    """
    price: float
    size: float