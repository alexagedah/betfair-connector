"""
The market_book.py module
"""
from typing import Literal, TypedDict

from .price_size import PriceSize


class ExchangePrices(TypedDict, total=False):
    """
    A dictionary type representing the exchange prices for a runner.

    Attributes
    ----------
    availableToBack : list[PriceSize]
        Price/size pairs available for backing this runner.
    availableToLay : list[PriceSize]
        Price/size pairs available for laying this runner.
    tradedVolume : list[PriceSize]
        Price/size pairs representing traded volumes at various prices.
    """
    availableToBack: list[PriceSize]
    availableToLay: list[PriceSize]
    tradedVolume: list[PriceSize]


class StartingPrices(TypedDict, total=False):
    """
    A dictionary type representing BSP data for a runner.

    Attributes
    ----------
    nearPrice : float
        The near-price projected BSP.
    farPrice : float
        The far-price projected BSP.
    backStakeTaken : list[PriceSize]
        The BSP back stake taken so far.
    layLiabilityTaken : list[PriceSize]
        The BSP lay liability taken so far.
    actualSP : float
        The actual BSP once the market is reconciled.
    """
    nearPrice: float
    farPrice: float
    backStakeTaken: list[PriceSize]
    layLiabilityTaken: list[PriceSize]
    actualSP: float


class Order(TypedDict, total=False):
    """
    A dictionary type representing an order on a runner (returned when the
    market-book is requested with an order projection).

    Attributes
    ----------
    betId : str
        The bet id.
    orderType : Literal["LIMIT", "LIMIT_ON_CLOSE", "MARKET_ON_CLOSE"]
        The order type.
    status : Literal["EXECUTION_COMPLETE", "EXECUTABLE"]
        The order status.
    persistenceType : Literal["LAPSE", "PERSIST", "MARKET_ON_CLOSE"]
        What to do with the order at turn-in-play.
    side : Literal["BACK", "LAY"]
        Back or lay.
    price : float
        The requested price.
    size : float
        The requested size.
    bspLiability : float
        The liability of a given BSP bet.
    placedDate : str
        The date the bet was placed (ISO 8601).
    avgPriceMatched : float
        The average matched price.
    sizeMatched : float
        The matched portion of the order.
    sizeRemaining : float
        The unmatched portion of the order.
    sizeLapsed : float
    sizeCancelled : float
    sizeVoided : float
    customerOrderRef : str
    customerStrategyRef : str
    """
    betId: str
    orderType: Literal["LIMIT", "LIMIT_ON_CLOSE", "MARKET_ON_CLOSE"]
    status: Literal["EXECUTION_COMPLETE", "EXECUTABLE"]
    persistenceType: Literal["LAPSE", "PERSIST", "MARKET_ON_CLOSE"]
    side: Literal["BACK", "LAY"]
    price: float
    size: float
    bspLiability: float
    placedDate: str
    avgPriceMatched: float
    sizeMatched: float
    sizeRemaining: float
    sizeLapsed: float
    sizeCancelled: float
    sizeVoided: float
    customerOrderRef: str
    customerStrategyRef: str


class Match(TypedDict, total=False):
    """
    A dictionary type representing a matched fragment of an order.

    Attributes
    ----------
    betId : str
    matchId : str
    price : float
    size : float
    side : Literal["BACK", "LAY"]
    matchDate : str
        ISO 8601 datetime.
    """
    betId: str
    matchId: str
    price: float
    size: float
    side: Literal["BACK", "LAY"]
    matchDate: str


class Runner(TypedDict, total=False):
    """
    A dictionary type representing a runner (selection) in a market book.

    Attributes
    ----------
    selectionId : int
        The unique id of the runner.
    handicap : float
        The handicap (for Asian handicap markets).
    status : Literal["ACTIVE", "REMOVED", "WINNER", "PLACED", "LOSER", "HIDDEN", "REMOVED_VACANT"]
        The status of the selection. Available for 90 days post-settlement.
    adjustmentFactor : float
        The adjustment factor applied if the selection was removed.
    lastPriceTraded : float
        The price of the most recent bet matched on this selection.
    totalMatched : float
        The total amount matched on this runner.
    removalDate : str
        The date the selection was removed (ISO 8601).
    sp : StartingPrices
        BSP data. Only present if price projection ``SP_AVAILABLE`` or
        ``SP_TRADED`` was requested.
    ex : ExchangePrices
        Exchange prices. Only present if an ``EX_*`` price projection was
        requested.
    orders : list[Order]
        Orders on this runner (requires an order projection).
    matches : list[Match]
        Matches on this runner (requires an order projection).
    """
    selectionId: int
    handicap: float
    status: Literal[
        "ACTIVE",
        "REMOVED",
        "WINNER",
        "PLACED",
        "LOSER",
        "HIDDEN",
        "REMOVED_VACANT",
    ]
    adjustmentFactor: float
    lastPriceTraded: float
    totalMatched: float
    removalDate: str
    sp: StartingPrices
    ex: ExchangePrices
    orders: list[Order]
    matches: list[Match]


class MarketBook(TypedDict, total=False):
    """
    A dictionary type representing the dynamic state of a market.

    Attributes
    ----------
    marketId : str
        The unique id of the market.
    isMarketDataDelayed : bool
        Whether the market data is delayed.
    status : Literal["INACTIVE", "OPEN", "SUSPENDED", "CLOSED"]
        The current status of the market.
    betDelay : int
        The delay (in seconds) before bets are processed.
    bspReconciled : bool
        Whether the market has been reconciled with the Betfair Starting Price.
    complete : bool
        Whether the market is considered complete.
    inplay : bool
        Whether the market is currently in-play.
    numberOfWinners : int
        The number of winners expected in the market.
    numberOfRunners : int
        The total number of runners in the market.
    numberOfActiveRunners : int
        The number of active runners in the market.
    lastMatchTime : str
        The most recent time an order was executed (ISO 8601).
    totalMatched : float
        The total monetary amount matched in the market.
    totalAvailable : float
        The total monetary amount available for betting in the market.
    crossMatching : bool
        Whether cross-matching is enabled for this market.
    runnersVoidable : bool
        Whether runners in this market can be voided.
    version : int
        The version number of the market book.
    runners : list[Runner]
        The runners in the market.
    """
    marketId: str
    isMarketDataDelayed: bool
    status: Literal["INACTIVE", "OPEN", "SUSPENDED", "CLOSED"]
    betDelay: int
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
