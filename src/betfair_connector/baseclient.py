import os
import time
from typing import Union, Tuple

import requests
import collections

from .exceptions import CertsError
from .utils import default_user_agent

IDENTITY_URL = "https://identitysso.betfair.com/api/"
IDENTITY_CERT_URL = "https://identitysso-cert.betfair.com/api/"
API_URL = "https://api.betfair.com/exchange/"
NAVIGATION_URL = (
    "https://api.betfair.com/exchange/betting/rest/v1/en/navigation/menu.json"
)
SESSION_TIME_OUT = 12 * 60 * 60
USER_AGENT = default_user_agent()

class BaseClient:
    """
    Class to handle authentication and session management for interacting with
    the Betfair API API.
    
    This class provides methods for managing sessions, authentication tokens,
    and certificates, and provides access to different API endpoints based on
    the user's certificates.
    
    Methods
    -------
    set_session_token(session_token: str):
        Sets the session token and records the current login time.
    client_logout() -> None:
        Resets the session token and login time, effectively logging out the user.
    session_expired() -> bool:
        Returns whether the session has expired based on the session timeout.
    cert() -> Union[Tuple[str], str]:
        Returns the SSL certificate required for the API, either as a tuple
        (cert, key) or a single .pem file.
    login_headers() -> dict:
        Returns the headers required for login requests.
    keep_alive_headers() -> dict:
        Returns the headers required for keep-alive requests during an active
        session.
    request_headers() -> dict:
        Returns the headers required for general API requests.
    """
    def __init__(
        self,
        lightweight: bool = False,
        session: requests.Session = None,
    ) -> None:
        """
        Initialize the BaseClient object for API operations with authentication and session management.

        Parameters
        ----------
        lightweight : bool, optional
            If True, the endpoints will return a raw dictionary instead of a
            resource, improving performance (default is False).
        session : requests.Session, optional
            An optional requests session object. If not provided, a new session
            will be created (default is None).
        """
        self.username = os.environ["BETFAIR_USERNAME"]
        self.password = os.environ["BETFAIR_PASSWORD"]
        self.app_key = os.environ["BETFAIR_API_KEY"]
        self.lightweight = lightweight
        self.session = session if session else requests
        self._login_time = None
        self.session_token = None
        self.identity_uri = IDENTITY_URL
        self.identity_cert_uri = IDENTITY_CERT_URL
        self.api_uri = API_URL
        self.navigation_uri = NAVIGATION_URL
        self.session_timeout = SESSION_TIME_OUT

    def set_session_token(self, session_token: str) -> None:
        """
        Set the session token and update the login time to the current time.

        Parameters
        ----------
        session_token : str
            The session token received during authentication.
        """
        self.session_token = session_token
        self._login_time = time.time()

    def client_logout(self) -> None:
        """
        Log the user out by resetting the session token and login time.
        """
        self.session_token = None
        self._login_time = None

    @property
    def session_expired(self) -> bool:
        """
        Check if the session has expired. A session is considered expired if the time
        since login exceeds half of the session timeout period.

        Returns
        -------
        bool
            True if the session has expired, otherwise False.
        """
        if not self._login_time or time.time() - self._login_time > (
            self.session_timeout / 2
        ):
            return True
        else:
            return False

    @property
    def cert(self) -> Tuple[str]:
        """
        Retrieve the SSL certificate for the API, looking in the specified
        directory.

        Returns
        -------
        Tuple[str]
            A tuple of certificate and key paths

        Raises
        ------
        CertsError
            If no valid certificates are found in the specified directory.
        """
        cert, key = None, None
        certs_path = os.environ["BETFAIR_CERTS_DIR"]
        for file in os.listdir(certs_path):
            ext = os.path.splitext(file)[-1]
            if ext in [".crt", ".cert"]:
                cert = os.path.join(certs_path, file)
            elif ext == ".key":
                key = os.path.join(certs_path, file)
        if cert and key:
            return (cert, key)
        msg = "Certificates not found in certs directory."
        hint = "(make sure .crt and .key pair is present)"
        raise CertsError(msg + hint)

    @property
    def login_headers(self) -> dict[str, str]:
        """
        Construct and return the headers required for login requests.

        Returns
        -------
        dict : [str, str]
            A dictionary containing login headers.
        """
        return {
            "Accept": "application/json",
            "X-Application": self.app_key,
            "content-type": "application/x-www-form-urlencoded",
            "User-Agent": USER_AGENT,
        }

    @property
    def keep_alive_headers(self) -> dict[str, str]:
        """
        Construct and return the headers required to keep a session alive.

        Returns
        -------
        dict : [str, str]
            A dictionary containing keep-alive headers.
        """
        return {
            "Accept": "application/json",
            "X-Application": self.app_key,
            "X-Authentication": self.session_token,
            "content-type": "application/x-www-form-urlencoded",
            "User-Agent": USER_AGENT,
        }

    @property
    def request_headers(self) -> dict[str, str]:
        """
        Construct and return the headers required for general API requests.

        Returns
        -------
        dict[str, str]
            A dictionary containing general request headers.
        """
        return {
            "X-Application": self.app_key,
            "X-Authentication": self.session_token,
            "content-type": "application/json",
            "Accept-Encoding": "gzip, deflate",
            "Connection": "keep-alive",
            "User-Agent": USER_AGENT,
        }
