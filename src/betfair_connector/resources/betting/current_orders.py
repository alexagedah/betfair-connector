"""
The current_orders.py module
"""
from typing import Literal, TypedDict

from .price_size import PriceSize


class CurrentOrder(TypedDict, total=False):
    """
    A dictionary type representing the current state of a market order.

    Attributes
    ----------
    betId : str
        The bet id of the original place order.
    marketId : str
        The market id the order is for.
    selectionId : int
        The selection id the order is for.
    handicap : float
        The handicap associated with the runner (Asian handicap markets).
    priceSize : PriceSize
        The price and size details of the order.
    bspLiability : float
        The liability of a BSP bet. Not the same as ``size``.
    side : Literal["BACK", "LAY"]
        The side of the bet.
    status : Literal["EXECUTABLE", "EXECUTION_COMPLETE"]
        ``EXECUTABLE`` means an unmatched amount remains. ``EXECUTION_COMPLETE``
        means no unmatched amount remains.
    persistenceType : Literal["LAPSE", "PERSIST", "MARKET_ON_CLOSE"]
        What to do with the order at turn-in-play.
    orderType : Literal["LIMIT", "LIMIT_ON_CLOSE", "MARKET_ON_CLOSE"]
        The order type.
    placedDate : str
        The date, to the second, the bet was placed (ISO 8601).
    matchedDate : str
        The date, to the second, of the last matched fragment (ISO 8601).
    averagePriceMatched : float
        The average price at which the bet was matched.
    sizeMatched : float
        The size of the bet that has been matched.
    sizeRemaining : float
        The size of the bet that remains unmatched.
    sizeLapsed : float
        The size of the bet that has lapsed.
    sizeCancelled : float
        The size of the bet that has been cancelled.
    sizeVoided : float
        The size of the bet that has been voided.
    regulatorCode : str
        The regulator code for the market (e.g. ``"GIBRALTAR REGULATOR"``).
    regulatorAuthCode : str
        The regulator authorisation code.
    customerOrderRef : str
        The per-instruction customer reference, if supplied at placement.
    customerStrategyRef : str
        The per-request customer strategy reference, if supplied at placement.
    """
    betId: str
    marketId: str
    selectionId: int
    handicap: float
    priceSize: PriceSize
    bspLiability: float
    side: Literal["BACK", "LAY"]
    status: Literal["EXECUTABLE", "EXECUTION_COMPLETE"]
    persistenceType: Literal["LAPSE", "PERSIST", "MARKET_ON_CLOSE"]
    orderType: Literal["LIMIT", "LIMIT_ON_CLOSE", "MARKET_ON_CLOSE"]
    placedDate: str
    matchedDate: str
    averagePriceMatched: float
    sizeMatched: float
    sizeRemaining: float
    sizeLapsed: float
    sizeCancelled: float
    sizeVoided: float
    regulatorCode: str
    regulatorAuthCode: str
    customerOrderRef: str
    customerStrategyRef: str


class CurrentOrderSummaryReport(TypedDict, total=False):
    """
    A dictionary type representing your current orders on Betfair.

    Attributes
    ----------
    currentOrders : list[CurrentOrder]
        The list of current orders returned. Always a list (possibly empty).
    moreAvailable : bool
        Whether more orders are available beyond this page.
    """
    currentOrders: list[CurrentOrder]
    moreAvailable: bool
