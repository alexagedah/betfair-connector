"""
The cleared_orders.py module
"""
from typing import Literal, TypedDict


class ItemDescription(TypedDict, total=False):
    """
    A dictionary type holding localised description fields for a cleared order
    item.

    Attributes
    ----------
    eventTypeDesc : str
        The event type (sport) description.
    eventDesc : str
        The event description.
    marketDesc : str
        The market description.
    marketType : str
        The market type (e.g. ``"MATCH_ODDS"``).
    marketStartTime : str
        The scheduled market start time (ISO 8601).
    runnerDesc : str
        The runner description.
    numberOfWinners : int
        The number of winners for the market.
    eachWayDivisor : float
        The Each Way divisor, for place markets.
    """
    eventTypeDesc: str
    eventDesc: str
    marketDesc: str
    marketType: str
    marketStartTime: str
    runnerDesc: str
    numberOfWinners: int
    eachWayDivisor: float


class ClearedOrderSummary(TypedDict, total=False):
    """
    Dictionary representing the summary of a cleared order.

    Attributes
    ----------
    eventTypeId : str
        The id of the event type bet on.
    eventId : str
        The id of the event bet on.
    marketId : str
        The id of the market bet on.
    selectionId : int
        The id of the selection bet on.
    handicap : float
        The handicap (for Asian handicap markets).
    betId : str
        The id of the bet.
    placedDate : str
        The date the bet order was placed by the customer (ISO 8601).
    persistenceType : Literal["LAPSE", "PERSIST", "MARKET_ON_CLOSE"]
        The turn-in-play persistence state of the order at bet placement time.
        Empty or omitted for true SP bets.
    orderType : Literal["LIMIT", "LIMIT_ON_CLOSE", "MARKET_ON_CLOSE"]
        The type of bet.
    side : Literal["BACK", "LAY"]
        Whether the bet was a back or lay bet.
    itemDescription : ItemDescription
        Ancillary localised description data for this item.
    betOutcome : Literal["WON", "LOST", "PLACE", "COMMISSION_REVERSAL"]
        The settlement outcome of the bet.
    priceRequested : float
        The average requested price across all settled bet orders under this
        item.
    settledDate : str
        The date and time the bet was settled by Betfair (ISO 8601).
    lastMatchedDate : str
        The date and time the last fragment of the bet was matched (ISO 8601).
    betCount : int
        The number of actual bets within this grouping.
    commission : float
        The cumulative commission paid by the customer across all bets under
        this item, in the account currency.
    priceMatched : float
        The average matched price across all settled bets (or fragments) under
        this item.
    priceReduced : bool
        If true, the matched price was affected by a reduction factor due to a
        runner removal.
    sizeSettled : float
        The cumulative bet size settled as matched or voided, in the account
        currency.
    profit : float
        The profit (or loss, if negative), in the account currency.
    sizeCancelled : float
        The amount of the bet that was available to be matched before
        cancellation or lapsing, in the account currency.
    customerOrderRef : str
        The per-instruction customer reference, if supplied at placement.
    customerStrategyRef : str
        The per-request customer strategy reference, if supplied at placement.
    """
    eventTypeId: str
    eventId: str
    marketId: str
    selectionId: int
    handicap: float
    betId: str
    placedDate: str
    persistenceType: Literal["LAPSE", "PERSIST", "MARKET_ON_CLOSE"]
    orderType: Literal["LIMIT", "LIMIT_ON_CLOSE", "MARKET_ON_CLOSE"]
    side: Literal["BACK", "LAY"]
    itemDescription: ItemDescription
    betOutcome: Literal["WON", "LOST", "PLACE", "COMMISSION_REVERSAL"]
    priceRequested: float
    settledDate: str
    lastMatchedDate: str
    betCount: int
    commission: float
    priceMatched: float
    priceReduced: bool
    sizeSettled: float
    profit: float
    sizeCancelled: float
    customerOrderRef: str
    customerStrategyRef: str


class ClearedOrderSummaryReport(TypedDict, total=False):
    """
    Dictionary representing cleared-order search results.

    Attributes
    ----------
    clearedOrders : list[ClearedOrderSummary]
        The list of cleared orders returned. Always a list (possibly empty).
    moreAvailable : bool
        Indicates whether there are further result items beyond this page. Note
        that the underlying data is highly time-dependent and a subsequent
        query with the same filters might return an empty result.
    """
    clearedOrders: list[ClearedOrderSummary]
    moreAvailable: bool
