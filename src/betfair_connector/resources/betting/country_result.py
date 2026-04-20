"""
The country_result.py module
"""
from typing import TypedDict


class CountryResult(TypedDict, total=False):
    """
    A dictionary type returned by `listCountries`.

    Attributes
    ----------
    countryCode : str
        The ISO-2 country code.
    marketCount : int
        Count of markets associated with this country.
    """
    countryCode: str
    marketCount: int
