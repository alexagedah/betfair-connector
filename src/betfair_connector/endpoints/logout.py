import logging
import time
import requests

from .baseendpoint import BaseEndpoint
from .. import resources
from ..exceptions import BetfairError, LogoutError, APIError, InvalidResponse
from ..utils import check_status_code
from ..compat import json

logger = logging.getLogger(__name__)


class Logout(BaseEndpoint):
    """
    Logout operations.
    """

    _error = LogoutError

    def __call__(
        self, session: requests.Session = None
    ) -> resources.LogoutResponse | None:
        """
        Makes logout request. If the request fails due to a transient
        server error, the failure is logged and None is returned instead
        of raising — the session will expire on its own.

        :param requests.session session: Requests session object

        :rtype: resources.LogoutResponse | None
        """
        try:
            (response, response_json, elapsed_time) = self.request(session=session)
        except BetfairError as e:
            logger.warning("Logout request failed: %s. Session will expire on its own.", e)
            self.client.client_logout()
            return None
        self.client.client_logout()
        return self.process_response(response_json)

    def request(
        self, method: str = None, params: dict = None, session: requests.Session = None
    ) -> tuple[requests.Response, dict, float]:
        session = session or self.client.session
        time_sent = time.time()
        try:
            response = session.post(
                self.url,
                headers=self.client.keep_alive_headers,
                timeout=(self.connect_timeout, self.read_timeout),
            )
        except requests.ConnectionError as e:
            raise APIError(None, exception=e)
        except Exception as e:
            raise APIError(None, exception=e)
        elapsed_time = time.time() - time_sent

        check_status_code(response)
        try:
            response_json = json.loads(response.content.decode("utf-8"))
        except ValueError:
            raise InvalidResponse(response.text)

        if self._error_handler:
            self._error_handler(response_json)
        return response, response_json, elapsed_time

    def _error_handler(
        self, response: dict, method: str = None, params: dict = None
    ) -> None:
        if response.get("status") != "SUCCESS":
            raise self._error(response)

    @property
    def url(self) -> str:
        return "%s%s" % (self.client.identity_uri, "logout")
