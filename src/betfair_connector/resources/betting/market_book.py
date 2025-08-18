"""
The market_book.py module
"""
# Imports
# Standard Library
from typing import Any, Literal, TypedDict 
# Local
from .price_size import PriceSize

class ExchangePrices(TypedDict):
    """
    A dictionary type representing the exchange prices for a runner.

    Attributes
    ----------
    availableToBack : list[PriceSize]
        A list of price and size pairs available for backing this runner.
    availableToLay : list[PriceSize]
        A list of price and size pairs available for laying this runner.
    tradedVolume : list[PriceSize]
        A list of price and size pairs representing the traded volumes at
        various prices.
    """
    availableToBack: list[PriceSize]
    availableToLay: list[PriceSize]
    tradedVolume: list[PriceSize]

class Runner(TypedDict):
    """
    A dictionary type representing the data about runners in a market

    Attributes
    ----------
    selectionId: int
        The unique id of the runner (selection)
    handicap: float
        The handicap
    status: Literal["ACTIVE","REMOVED","WINNER","PLACED","LOSER","HIDDEN"]
        The status of the selection. Runner status information is available for
        90 days following market settlement. 
    adjustmentFactor: float
        The adjustment factor applied if the selection is removed
    lastPriceTraded: float
        THe price of the most recent bet matched on this selection
    totalMathced: float
        The total amount mathced on this runner
    ex: ExchangePrices
        The Exchange prices available for this runner
    """
    selectionId: int
    handicap: float
    status: Literal["ACTIVE", "REMOVED", "WINNER", "PLACED", "LOSER", "HIDDEN"]
    adjustmentFactor: float
    lastPriceTraded: float
    totalMatched: float
    ex: ExchangePrices

class MarketBook(TypedDict):
    """
    A dictionary type representing the state of a market on a Betfair 

    Attributes
    ----------
    marketId : float
        The unique identifier of the market.
    isMarketDataDelayed : bool
        Indicates whether the market data is delayed.
    status : Literal["OPEN", "CLOSED"]
        The current status of the market. Can be:
        - "OPEN": The market is active and accepting bets.
        - "CLOSED": The market is no longer accepting bets.
    betDelay : float
        The delay (in seconds) before bets are processed.
    bspReconciled : bool
        Indicates if the market has been reconciled with the Betfair Starting Price (BSP).
    complete : bool
        Whether the market is considered complete.
    inplay : bool
        Indicates if the market is currently in-play (live).
    numberOfWinners : int
        The number of winners expected in the market.
    numberOfRunners : int
        The total number of runners (participants) in the market.
    numberOfActiveRunners : int
        The number of active runners in the market (not withdrawn or voided).
    lastMatchTime: str
        The most recent time an order was executed in (ISO 8601 format)
    totalMatched : float
        The total monetary amount matched in the market.
    totalAvailable : float
        The total monetary amount available for betting in the market.
    crossMatching : bool
        Indicates whether cross-matching is enabled for this market.
    runnersVoidable : bool
        Whether runners in this market can be voided.
    version : int
    runners : dict[str, Any]
        A dictionary containing information about the runners (participants) in the market. 
        The keys are runner-specific identifiers, and the values contain runner-specific data.
    """
    marketId: str
    isMarketDataDelayed: bool
    status: Literal["OPEN","CLOSED"]
    betDelay: float
    bspReconciled: bool
    complete: bool
    inplay: bool
    numberOfWinners: int
    numberOfRunners: int
    numberOfActiveRunners: int
    lastMatchTime: str
    totalMatched: float
    totalAvailable: float
    crossMatching: bool
    runnersVoidable: bool
    version: int
    runners: list[Runner]