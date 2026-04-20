"""
The market_catalogue.py module
"""
from typing import Any, Literal, TypedDict

from .event_result import Event
from .event_type_result import EventType
from .competition import Competition


class PriceLadderDescription(TypedDict, total=False):
    """
    A dictionary type describing the price ladder of a market.

    Attributes
    ----------
    type : Literal["CLASSIC", "FINEST", "LINE_RANGE"]
        The type of price ladder used on this market.
    """
    type: Literal["CLASSIC", "FINEST", "LINE_RANGE"]


class MarketLineRangeInfo(TypedDict, total=False):
    """
    A dictionary type describing the line range of a LINE market.

    Attributes
    ----------
    maxUnitValue : float
        The maximum value for the outcome, in market units.
    minUnitValue : float
        The minimum value for the outcome, in market units.
    interval : float
        The gap between valid lines.
    marketUnit : str
        The unit of measurement (e.g. ``"goals"``, ``"runs"``).
    """
    maxUnitValue: float
    minUnitValue: float
    interval: float
    marketUnit: str


class MarketDescription(TypedDict, total=False):
    """
    A dictionary type describing a market's static metadata.

    Attributes
    ----------
    persistenceEnabled : bool
        Whether orders can be persisted.
    bspMarket : bool
        Whether Betfair Starting Price is available.
    marketTime : str
        The scheduled start time of the market (ISO 8601).
    suspendTime : str
        The time the market gets suspended (ISO 8601).
    settleTime : str
        The time the market was settled (ISO 8601).
    bettingType : Literal["ODDS", "LINE", "RANGE", "ASIAN_HANDICAP_DOUBLE_LINE", "ASIAN_HANDICAP_SINGLE_LINE"]
        The betting type of the market.
    turnInPlayEnabled : bool
        Whether the market will turn in-play.
    marketType : str
        The market type (e.g. ``"MATCH_ODDS"``).
    regulator : str
        The market regulator.
    marketBaseRate : float
        The commission rate applicable to the market.
    discountAllowed : bool
        Whether the user's discount rate applies.
    wallet : str
        The wallet on which the market operates.
    rules : str
        The market rules (HTML).
    rulesHasDate : bool
        Whether the market rules contain a date.
    eachWayDivisor : float
        The divisor for Each Way bets.
    clarifications : str
        Any additional information about the rules.
    priceLadderDescription : PriceLadderDescription
        Details about the price ladder in use on this market.
    lineRangeInfo : MarketLineRangeInfo
        For LINE markets, the range/interval/units description.
    raceType : str
        The race type (horse racing / greyhounds).
    """
    persistenceEnabled: bool
    bspMarket: bool
    marketTime: str
    suspendTime: str
    settleTime: str
    bettingType: Literal[
        "ODDS",
        "LINE",
        "RANGE",
        "ASIAN_HANDICAP_DOUBLE_LINE",
        "ASIAN_HANDICAP_SINGLE_LINE",
    ]
    turnInPlayEnabled: bool
    marketType: str
    regulator: str
    marketBaseRate: float
    discountAllowed: bool
    wallet: str
    rules: str
    rulesHasDate: bool
    eachWayDivisor: float
    clarifications: str
    priceLadderDescription: PriceLadderDescription
    lineRangeInfo: MarketLineRangeInfo
    raceType: str


class RunnerCatalog(TypedDict, total=False):
    """
    A dictionary type describing a runner entry in a market catalogue.

    Attributes
    ----------
    selectionId : int
        The unique id for the selection.
    runnerName : str
        The name of the runner.
    handicap : float
        The handicap for the runner (Asian handicap markets).
    sortPriority : int
        The sort priority of the runner.
    metadata : dict[str, str]
        Metadata associated with the runner (e.g. jockey, trainer).
    """
    selectionId: int
    runnerName: str
    handicap: float
    sortPriority: int
    metadata: dict[str, str]


class MarketCatalogue(TypedDict, total=False):
    """
    A dictionary type returned by `listMarketCatalogue`.

    Attributes
    ----------
    marketId : str
        The unique id for the market.
    marketName : str
        The name of the market.
    marketStartTime : str
        The scheduled start time of the market (ISO 8601). Only returned when
        the ``MARKET_START_TIME`` projection is requested.
    description : MarketDescription
        Detailed metadata about the market.
    totalMatched : float
        The total amount matched on the market.
    runners : list[RunnerCatalog]
        The runners in the market.
    eventType : EventType
        The event type (sport).
    competition : Competition
        The competition associated with the market.
    event : Event
        The event associated with the market.
    """
    marketId: str
    marketName: str
    marketStartTime: str
    description: MarketDescription
    totalMatched: float
    runners: list[RunnerCatalog]
    eventType: EventType
    competition: Competition
    event: Event
