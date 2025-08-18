# Imports
# Standard Library
import logging
from typing import Union, Tuple
import requests
# Local
from .baseclient import BaseClient
from . import endpoints

logger = logging.getLogger(__name__)

class APIClient(BaseClient):
    """
    API client for performing Betfair API operations.

    This class provides an interface to interact with the Betfair API, handling
    authentication, session management, and making requests to various Betfair
    API endpoints like betting, account information, login, and more.
    The class inherits from the BaseClient class therefore has all the
    attributes and methods associated with this class as well.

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
        Retrieves account information and performs account-related actions.
    navigation : endpoints.Navigation
        Retrieves navigation data or menus from the API.
    scores : endpoints.Scores
        Retrieves scores or live event data.
    streaming : endpoints.Streaming
        Handles live streaming data from the API.
    in_play_service : endpoints.InPlayService
        Manages in-play betting operations.
    race_card : endpoints.RaceCard
        Retrieves race card data for horse racing events.
    historic : endpoints.Historic
        Retrieves historic Betfair data.

    Methods
    -------

    Examples
    --------
    >>> client = APIClient(username="user", password="pass", app_key="app_key", certs="/path/to/certs")
    >>> client.login()
    >>> client.betting.get_market_catalogue()
    """
    def __init__(
        self,
        locale: str = None,
        lightweight: bool = False,
        session: requests.Session = None,
    ) -> None:
        """
        Creates API client for API operations and logs in.

        Parameters
        ----------
        username : str
            Betfair username.
        password : str, optional
            Betfair password for the supplied username. If `None`, the password will
            be retrieved from the `.bashprofile`.
        app_key : str, optional
            Application Key for the account. If `None`, the app key will be retrieved
            from the `.bashprofile`.
        certs : str, optional
            Directory path for SSL certificates. If `None`, defaults to the
            `/certs` directory.
        cert_files : Union[Tuple[str, str], str, None], optional
            SSL client certificate files. Can be a string specifying a path to a single
            `.pem` file, a tuple specifying a ('cert', 'key') file pair, or `None` to use
            the `certs` parameter.
        lightweight : bool, optional
            If `True`, the endpoints will return Python dictionaries instead of resource objects,
            resulting in faster response times. Default is `False`.
        session : requests.Session, optional
            A pre-configured `requests.Session` object. If `None`, a new session will be
            created for each request.
        """
        logger.debug("Connecting to Betfair API...")
        super(APIClient, self).__init__(
            lightweight=lightweight,
            session=session,
        )
        self.login = endpoints.Login(self)
        self.login()
        self.keep_alive = endpoints.KeepAlive(self)
        self.logout = endpoints.Logout(self)
        self.betting = endpoints.Betting(self)
        self.account = endpoints.Account(self)

    def __repr__(self) -> str:
        """Return the string representation of the instance of the APIClient
        class
        """
        return "<APIClient [%s]>" % self.username

    def __str__(self) -> str:
        """Return the human-readable string representation of the instance of
        the APIClient class
        """
        return "APIClient"
