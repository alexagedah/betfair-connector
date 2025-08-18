"""
The account_funds.py module contains the AccountFunds class
"""
# Imports
# Standard Library
from typing import Any, Literal, TypedDict 

class AccountFunds(TypedDict):
    """
    A dictionary type representing the funds in the Betfair Account

    Attributes
    ----------
    availableToBetBalance : float
    exposure : float
    retainedCommission : float
    exposureLimit : float
    discountRate : float
    pointsBalance : float
    wallet : Literal["UK"]
    """
    availableToBetBalance: float
    exposure: float
    retainedCommission: float
    exposureLimit: float
    discountRate: float
    pointsBalance: float
    wallet: Literal["UK"]