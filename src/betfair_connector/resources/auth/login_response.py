"""
The login_response.py module
"""
from typing import Literal, TypedDict


class LoginResponse(TypedDict, total=False):
    """
    A dictionary type returned by the certificate login endpoint
    (`identitysso-cert.betfair.com/api/certlogin`).

    Attributes
    ----------
    sessionToken : str
        The session token. Present when ``loginStatus`` is ``SUCCESS``.
    loginStatus : Literal["SUCCESS", "FAIL"]
        The overall status of the login attempt.
    """
    sessionToken: str
    loginStatus: Literal["SUCCESS", "FAIL"]
