"""
The market_type_result.py module
"""
from typing import TypedDict


class MarketTypeResult(TypedDict, total=False):
    """
    A dictionary type returned by `listMarketTypes`.

    Attributes
    ----------
    marketType : str
        The market type (e.g. ``"MATCH_ODDS"``, ``"NEXT_GOAL"``).
    marketCount : int
        Count of markets associated with this market type.
    """
    marketType: str
    marketCount: int
