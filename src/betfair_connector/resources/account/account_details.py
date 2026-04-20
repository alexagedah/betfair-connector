"""
The account_details.py module
"""
from typing import TypedDict


class AccountDetails(TypedDict, total=False):
    """
    A dictionary type returned by `getAccountDetails`.

    Attributes
    ----------
    currencyCode : str
        The ISO-4217 currency code for the account.
    firstName : str
        The first name of the account holder.
    lastName : str
        The last name of the account holder.
    localeCode : str
        The locale code for the account.
    region : str
        The region of the account.
    timezone : str
        The timezone of the account.
    discountRate : float
        The customer's discount rate (fraction: e.g. ``0.02`` for 2%).
    pointsBalance : int
        The customer's Betfair points balance.
    countryCode : str
        The ISO-3166-1 alpha-2 country code for the account.
    """
    currencyCode: str
    firstName: str
    lastName: str
    localeCode: str
    region: str
    timezone: str
    discountRate: float
    pointsBalance: int
    countryCode: str
