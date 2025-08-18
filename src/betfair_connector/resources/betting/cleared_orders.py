"""

"""
# Imports
from typing import Literal, TypedDict

class ClearedOrderSummary(TypedDict, total=False):
    """
    Dictionary representing the summary of a cleared order

    Attributes
    ----------
    eventTypeId: str
        The id of the event type bet on.
    eventId: str
        The id of the event bet on.
    marketID: str
        The id of the market bet on. 
    selectionID: 
    The id of the selection bet on
    handicap: float
        The handicap.  Enter the specific handicap value (returned by RUNNER in
        listMaketBook) if the market is an Asian handicap market
    betId: str
        The id of the bet.
    placedDate: str
        The date the bet order was placed by the customer. 
    persistenceType: PersistenceType
        The turn in play persistence state of the order at bet placement time.
        This field will be empty or omitted on true SP bets.
    orderType: OrderType
        The type of bet (e.g standard limited-liability Exchange bet (LIMIT), a
        standard BSP bet (MARKET_ON_CLOSE), or a minimum-accepted-price BSP bet
        (LIMIT_ON_CLOSE)). If the bet has a OrderType of MARKET_ON_CLOSE and a
        persistenceType of MARKET_ON_CLOSE then it is a bet which has transitioned
        from LIMIT to MARKET_ON_CLOSE.
    side: Literal["BACK","LAY"]
        Whether the bet was a back or lay bet
    itemDescription: ItemDescription
        A container for all the ancillary data and localised text valid for this
        Item
    betOutcome: Literal["WON","LOST"]
        The settlement outcome of the bet. Tri-state (WIN/LOSE/PLACE) to account
        for Each Way bets where the place portion of the bet won but the win
        portion lost. The profit/loss amount in this case could be positive or
        negative depending on the price matched at.
    priceRequested: float
        The average requested price across all settled bet orders under this
        Item. Available at SIDE groupBy level or lower. For LINE markets this is
        the line position requested. For LINE markets this is the line position
        requested.
    settledDate: str
        The date and time the bet order was settled by Betfair. 
    lastMatchedDate: str
        The date and time the last bet order was matched by Betfair. Available on
        Settled orders only.
    betCount: int
        The number of actual bets within this grouping
    commision: float
        The cumulative amount of commission paid by the customer across all bets
        under this Item, in the account currency.
    priceMatched: float
        The average matched price across all settled bets or bet fragments under
    priceReduced: bool
        If true, then the matched price was affected by a reduction factor due
        to of a runner removal from this Horse Racing market.
    sizeSettled: float
        The cumulative bet size that was settled as matched or voided under this
        Item, in the account currency.
    profit: float
        The profit or loss (negative profit) gained on this line, in the account
        currency
    sizeCanceled: float
        The amount of the bet that was available to be matched, before cancellation
        or lapsing, in the account currency
    """
    eventTypeId: str
    eventId: str
    marketID: str
    selectionID: int
    handicap: float
    betId: str
    placedDate: str
    persistenceType: Literal["LAPSE", "PERSIST"]
    orderType: str
    side: Literal["BACK", "LAY"]
    itemDescription: dict
    betOutcome: Literal["WON", "LOST"]
    priceRequested: float
    settledDate: str
    lastMatchedDate: str
    betCount: int
    commission: float
    priceMatched: float
    priceReduced: bool
    sizeSettled: float
    profit: float
    sizeCanceled: float

class ClearedOrderSummaryReport(TypedDict):
    """
    Dictionary represening search results

    Attributes
    ----------
    clearOrders : list[ClearOrderSummary]
        The list of cleared orders returned by your query. This will be a valid
        list (i.e. empty or non-empty but never 'null').
    moreAvailable : bool
        Indicates whether there are further result items beyond this page. Note
        that underlying data is highly time-dependent and the subsequent search
        orders query might return an empty result.
    """
    clearedOrders: list[ClearedOrderSummary]
    moreAvailable: bool