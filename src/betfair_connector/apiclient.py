import logging
import requests

from .baseclient import BaseClient
from . import endpoints

logger = logging.getLogger(__name__)


class APIClient(BaseClient):
    """
    API client for performing Betfair API operations.

    Handles authentication, session management, and requests to Betfair's
    login, keep-alive, logout, betting, and account endpoints. Credentials and
    the SSL certificate directory are read from the environment; see
    ``BaseClient``.

    Attributes
    ----------
    login : endpoints.Login
        Handles login operations.
    keep_alive : endpoints.KeepAlive
        Keeps the session alive by making a keep-alive request.
    logout : endpoints.Logout
        Logs the user out of the Betfair API.
    betting : endpoints.Betting
        Handles betting-related operations.
    account : endpoints.Account
        Retrieves account information.

    Examples
    --------
    >>> client = APIClient()
    >>> client.betting.list_event_types()
    """
    def __init__(
        self,
        session: requests.Session = None,
        lightweight: bool = True,
    ) -> None:
        """
        Creates API client for API operations and logs in.

        Parameters
        ----------
        session : requests.Session, optional
            A pre-configured ``requests.Session`` object. If ``None``, the
            module-level ``requests`` functions are used per request.
        lightweight : bool, optional
            Accepted for backward compatibility. Ignored — endpoints always
            return plain dictionaries (TypedDicts).
        """
        logger.debug("Connecting to Betfair API...")
        super(APIClient, self).__init__(session=session, lightweight=lightweight)
        self.login = endpoints.Login(self)
        self.login()
        self.keep_alive = endpoints.KeepAlive(self)
        self.logout = endpoints.Logout(self)
        self.betting = endpoints.Betting(self)
        self.account = endpoints.Account(self)

    def __repr__(self) -> str:
        return "<APIClient [%s]>" % self.username

    def __str__(self) -> str:
        return "APIClient"
