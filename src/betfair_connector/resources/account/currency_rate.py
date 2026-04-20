"""
The currency_rate.py module
"""
from typing import TypedDict


class CurrencyRate(TypedDict, total=False):
    """
    A dictionary type returned by `listCurrencyRates`.

    Attributes
    ----------
    currencyCode : str
        The three-letter ISO-4217 currency code.
    rate : float
        The exchange rate relative to the requested ``fromCurrency``.
    """
    currencyCode: str
    rate: float
