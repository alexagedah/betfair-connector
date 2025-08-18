"""
The current_orders.py module
"""
# Imports
# Standard Library
from typing import Any, Literal, Required, TypedDict
# Local
from .price_size import PriceSize

class CurrentOrder(TypedDict, total=False):
    """
    Represents the current state of a market order on Betfair.
    
    Attributes
    ----------
    betId : str
        The bet ID of the original place order.
    marketId : str
        The market id the order is for.
    selectionId : int
        The selection id the order is for.
    handicap : float
        The handicap associated with the runner in case of Asian handicap markets,
        null otherwise.
    priceSize : PriceSize
        The price and size details of the order.
    bspLiability : float
        Not to be confused with size. This is the liability of a given BSP bet.
    side : Literal["BACK","LAY"]
        The side of the bet, either 'BACK' or 'LAY'.
    status : Literal["EXECUTABLE","EXECUTION_COMPLETE"]
        Either EXECUTABLE (an unmatched amount remains) or EXECUTION_COMPLETE
        (no unmatched amount remains).
    persistenceType : Literal["LAPSE","PERSIST"]
        What to do with the order at turn-in-play. Lapse cancels the order
        automatically when the market is turned in play if the bet is unmatched.
        Persist persists the unmathed oredr to in-play
    orderType : Literal["LIMIT","LIMIT_ON_CLOSE","MARKET_ON_CLOSE"]
        BSP Order type.
    placedDate : str
        The date, to the second, the bet was placed (ISO 8601 format).
    matchedDate: str
        The date, to the second, of the last matched bet fragment
        (ISO 8601 format)
    averagePriceMatched : float
        The average price at which the bet was matched.
    sizeMatched : float
        The size of the bet that has been matched.
    sizeRemaining : float
        The size of the bet that remains unmatched.
    sizeLapsed : float
        The size of the bet that has lapsed.
    sizeCancelled : float
        The size of the bet that has been canceled.
    sizeVoided : float
        The size of the bet that has been voided.
    regulatorAuthCode : str
    regulatorCode : str
        The regulator code for the market (e.g., 'GIBRALTAR REGULATOR').
    customerOrderRef : str
    sourceIdKey : str
    sourceIdDescription : str
    """
    betId: Required[str]
    marketId: Required[str]
    selectionId: Required[int]
    handicap: Required[float]
    priceSize: Required[PriceSize]
    bspLiability: Required[float]
    side: Required[Literal["BACK", "LAY"]]
    status: Required[Literal["EXECUTABLE", "EXECUTION_COMPLETE"]]
    persistenceType: Required[Literal["LAPSE", "PERSIST"]]
    orderType: Required[Literal["LIMIT", "LIMIT_ON_CLOSE", "MARKET_ON_CLOSE"]]
    placedDate: Required[str]
    matchedDate: Required[str]
    averagePriceMatched: float
    sizeMatched: float
    sizeRemaining: float
    sizeLapsed: float
    sizeCancelled: float
    sizeVoided: float
    regulatorCode: str

class CurrentOrderSummaryReport(TypedDict):
    """
    A dictionary type representing your current orders on Betfair

    Attributes
    ----------
    currentOrders : list[CurrentOrder]
    moreAvailable : bool
    """
    currentOrders: list[CurrentOrder]
    moreAvailable: bool