"""
The time_range_result.py module
"""
from typing import TypedDict


class TimeRange(TypedDict, total=False):
    """
    A dictionary type representing an ISO-8601 time range.

    Attributes
    ----------
    from : str
        The start of the range (ISO 8601 format). Use the ``"from"`` key —
        Python keyword, so not accessible as an attribute.
    to : str
        The end of the range (ISO 8601 format).
    """
    # "from" is a Python keyword; only usable via key access in TypedDicts.
    to: str


class TimeRangeResult(TypedDict, total=False):
    """
    A dictionary type returned by `listTimeRanges`.

    Attributes
    ----------
    timeRange : TimeRange
        The time range.
    marketCount : int
        Count of markets associated with this time range.
    """
    timeRange: TimeRange
    marketCount: int
