"""
The logout_response.py module
"""
from typing import Literal, TypedDict


class LogoutResponse(TypedDict, total=False):
    """
    A dictionary type returned by the logout endpoint
    (`identitysso.betfair.com/api/logout`).

    Attributes
    ----------
    token : str
        The session token that was logged out.
    product : str
        The product name.
    status : Literal["SUCCESS", "FAIL"]
        The status of the logout request.
    error : str
        The error reason if ``status`` is ``FAIL``.
    """
    token: str
    product: str
    status: Literal["SUCCESS", "FAIL"]
    error: str
