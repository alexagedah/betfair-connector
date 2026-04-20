"""
The keep_alive_response.py module
"""
from typing import Literal, TypedDict


class KeepAliveResponse(TypedDict, total=False):
    """
    A dictionary type returned by the keep-alive endpoint
    (`identitysso.betfair.com/api/keepAlive`).

    Attributes
    ----------
    token : str
        The refreshed session token.
    product : str
        The product name.
    status : Literal["SUCCESS", "FAIL"]
        The status of the keep-alive request.
    error : str
        The error reason if ``status`` is ``FAIL``.
    """
    token: str
    product: str
    status: Literal["SUCCESS", "FAIL"]
    error: str
