"""
The venue_result.py module
"""
from typing import TypedDict


class VenueResult(TypedDict, total=False):
    """
    A dictionary type returned by `listVenues`.

    Attributes
    ----------
    venue : str
        The venue name.
    marketCount : int
        Count of markets associated with this venue.
    """
    venue: str
    marketCount: int
