"""
The account_statement.py module
"""
from typing import Literal, TypedDict


class StatementLegacyData(TypedDict, total=False):
    """
    A dictionary type holding legacy-format detail for a statement item.

    Attributes
    ----------
    avgPrice : float
    betSize : float
    betType : str
    betCategoryType : str
    commissionRate : str
    eventId : int
    eventTypeId : int
    fullMarketName : str
    grossBetAmount : float
    marketName : str
    marketType : str
    placedDate : str
        ISO 8601 datetime.
    selectionId : int
    selectionName : str
    startDate : str
        ISO 8601 datetime.
    transactionType : str
    transactionId : int
    winLose : str
    avgPriceRaw : float
    handicap : float
    deadHeatPriceDivisor : float
    """
    avgPrice: float
    betSize: float
    betType: str
    betCategoryType: str
    commissionRate: str
    eventId: int
    eventTypeId: int
    fullMarketName: str
    grossBetAmount: float
    marketName: str
    marketType: str
    placedDate: str
    selectionId: int
    selectionName: str
    startDate: str
    transactionType: str
    transactionId: int
    winLose: str
    avgPriceRaw: float
    handicap: float
    deadHeatPriceDivisor: float


class StatementItem(TypedDict, total=False):
    """
    A dictionary type representing a single entry in the account statement.

    Attributes
    ----------
    refId : str
        The reference id for the item.
    itemDate : str
        The date the item was posted (ISO 8601).
    amount : float
        The amount of money movement on the account.
    balance : float
        The account balance after the movement.
    itemClass : Literal["UNKNOWN"]
        The class of the item. Currently only ``UNKNOWN``.
    itemClassData : dict[str, str]
        Class-specific data for the item.
    legacyData : StatementLegacyData
        The legacy-format detail for the item.
    """
    refId: str
    itemDate: str
    amount: float
    balance: float
    itemClass: Literal["UNKNOWN"]
    itemClassData: dict[str, str]
    legacyData: StatementLegacyData


class AccountStatementReport(TypedDict, total=False):
    """
    A dictionary type returned by `getAccountStatement`.

    Attributes
    ----------
    accountStatement : list[StatementItem]
        The list of statement items.
    moreAvailable : bool
        Whether more items are available beyond this page.
    """
    accountStatement: list[StatementItem]
    moreAvailable: bool
