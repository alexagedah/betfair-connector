"""
The place_orders.py module
"""
from typing import Literal, TypedDict


class LimitOrder(TypedDict, total=False):
    """
    A dictionary type describing a `LIMIT` order.

    Attributes
    ----------
    size : float
        The size of the bet. Either ``size`` or ``betTargetSize`` (with
        ``betTargetType``) is required.
    price : float
        The limit price.
    persistenceType : Literal["LAPSE", "PERSIST", "MARKET_ON_CLOSE"]
        What to do with the order at turn-in-play.
    timeInForce : Literal["FILL_OR_KILL"]
        The type of TimeInForce value to use.
    minFillSize : float
        An optional field used if ``timeInForce`` is specified.
    betTargetType : Literal["BACKERS_PROFIT", "PAYOUT"]
        The target type for the bet when ``betTargetSize`` is used.
    betTargetSize : float
        The size of the bet target.
    """
    size: float
    price: float
    persistenceType: Literal["LAPSE", "PERSIST", "MARKET_ON_CLOSE"]
    timeInForce: Literal["FILL_OR_KILL"]
    minFillSize: float
    betTargetType: Literal["BACKERS_PROFIT", "PAYOUT"]
    betTargetSize: float


class LimitOnCloseOrder(TypedDict):
    """
    A dictionary type describing a `LIMIT_ON_CLOSE` BSP order.

    Attributes
    ----------
    liability : float
        The maximum liability.
    price : float
        The limit price of the bet (expressed as odds).
    """
    liability: float
    price: float


class MarketOnCloseOrder(TypedDict):
    """
    A dictionary type describing a `MARKET_ON_CLOSE` BSP order.

    Attributes
    ----------
    liability : float
        The size of the bet.
    """
    liability: float


class PlaceInstruction(TypedDict, total=False):
    """
    A dictionary type describing a single place-order instruction.

    Attributes
    ----------
    orderType : Literal["LIMIT", "LIMIT_ON_CLOSE", "MARKET_ON_CLOSE"]
        The order type.
    selectionId : int
        The selection id the bet is for.
    handicap : float
        The handicap (Asian handicap markets).
    side : Literal["BACK", "LAY"]
        Back or lay.
    limitOrder : LimitOrder
        Required if ``orderType`` is ``LIMIT``.
    limitOnCloseOrder : LimitOnCloseOrder
        Required if ``orderType`` is ``LIMIT_ON_CLOSE``.
    marketOnCloseOrder : MarketOnCloseOrder
        Required if ``orderType`` is ``MARKET_ON_CLOSE``.
    customerOrderRef : str
        An optional per-instruction reference (up to 32 chars).
    """
    orderType: Literal["LIMIT", "LIMIT_ON_CLOSE", "MARKET_ON_CLOSE"]
    selectionId: int
    handicap: float
    side: Literal["BACK", "LAY"]
    limitOrder: LimitOrder
    limitOnCloseOrder: LimitOnCloseOrder
    marketOnCloseOrder: MarketOnCloseOrder
    customerOrderRef: str


class PlaceInstructionReport(TypedDict, total=False):
    """
    A dictionary type returned for each instruction in a placeOrders response.

    Attributes
    ----------
    status : Literal["SUCCESS", "FAILURE", "TIMEOUT"]
        The status of the instruction.
    errorCode : str
        The error code if ``status`` is not ``SUCCESS``.
    orderStatus : Literal["PENDING", "EXECUTION_COMPLETE", "EXECUTABLE", "EXPIRED"]
        The status of the order. ``EXECUTABLE`` means an unmatched amount
        remains; ``EXECUTION_COMPLETE`` means there is no unmatched amount.
    instruction : PlaceInstruction
        The echoed place instruction.
    betId : str
        The bet id of the resulting order.
    placedDate : str
        The date, to the second, the bet was placed (ISO 8601).
    averagePriceMatched : float
        The average price at which the bet was matched.
    sizeMatched : float
        The portion of the order matched.
    """
    status: Literal["SUCCESS", "FAILURE", "TIMEOUT"]
    errorCode: str
    orderStatus: Literal["PENDING", "EXECUTION_COMPLETE", "EXECUTABLE", "EXPIRED"]
    instruction: PlaceInstruction
    betId: str
    placedDate: str
    averagePriceMatched: float
    sizeMatched: float


class PlaceExecutionReport(TypedDict, total=False):
    """
    A dictionary type returned by `placeOrders`.

    Attributes
    ----------
    customerRef : str
        The echoed customer reference, if one was supplied.
    status : Literal["SUCCESS", "FAILURE", "PROCESSED_WITH_ERRORS", "TIMEOUT"]
        The overall status of the place execution.
    errorCode : str
        The error code if ``status`` is not ``SUCCESS``.
    marketId : str
        The market the orders were placed on.
    instructionReports : list[PlaceInstructionReport]
        The per-instruction reports.
    """
    customerRef: str
    status: Literal["SUCCESS", "FAILURE", "PROCESSED_WITH_ERRORS", "TIMEOUT"]
    errorCode: str
    marketId: str
    instructionReports: list[PlaceInstructionReport]
