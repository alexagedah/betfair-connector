import requests

from .baseendpoint import BaseEndpoint
from .. import resources
from ..utils import clean_locals
from ..filters import time_range


class Account(BaseEndpoint):
    """
    Account operations.
    """

    URI = "AccountAPING/v1.0/"
    connect_timeout = 6.05

    def get_account_funds(
        self,
        wallet: str = None,
        session: requests.Session = None,
    ) -> resources.AccountFunds:
        """
        Get available to bet amount.

        :param str wallet: Name of the wallet in question
        :param requests.session session: Requests session object

        :rtype: resources.AccountFunds
        """
        params = clean_locals(locals())
        method = "%s%s" % (self.URI, "getAccountFunds")
        (response, response_json, elapsed_time) = self.request(method, params, session)
        return self.process_response(response_json)

    def get_account_details(
        self,
        session: requests.Session = None,
    ) -> resources.AccountDetails:
        """
        Returns the details relating to your account, including your discount
        rate and Betfair point balance.

        :param requests.session session: Requests session object

        :rtype: resources.AccountDetails
        """
        params = clean_locals(locals())
        method = "%s%s" % (self.URI, "getAccountDetails")
        (response, response_json, elapsed_time) = self.request(method, params, session)
        return self.process_response(response_json)

    def get_account_statement(
        self,
        locale: str = None,
        from_record: int = None,
        record_count: int = None,
        item_date_range: dict = time_range(),
        include_item: str = None,
        wallet: str = None,
        session: requests.Session = None,
    ) -> resources.AccountStatementReport:
        """
        Get account statement.

        :param str locale: The language to be used where applicable
        :param int from_record: Specifies the first record that will be
        returned
        :param int record_count: Specifies the maximum number of records to be
        returned
        :param dict item_date_range: Return items with an ``itemDate`` within
        this date range
        :param str include_item: Which items to include; defaults to ALL
        :param str wallet: Which wallet to return statementItems for
        :param requests.session session: Requests session object

        :rtype: resources.AccountStatementReport
        """
        params = clean_locals(locals())
        method = "%s%s" % (self.URI, "getAccountStatement")
        (response, response_json, elapsed_time) = self.request(method, params, session)
        return self.process_response(response_json)

    def list_currency_rates(
        self,
        from_currency: str = None,
        session: requests.Session = None,
    ) -> list[resources.CurrencyRate]:
        """
        Returns a list of currency rates based on the given currency.

        :param str from_currency: The currency from which the rates are
        computed
        :param requests.session session: Requests session object

        :rtype: list[resources.CurrencyRate]
        """
        params = clean_locals(locals())
        method = "%s%s" % (self.URI, "listCurrencyRates")
        (response, response_json, elapsed_time) = self.request(method, params, session)
        return self.process_response(response_json)

    @property
    def url(self) -> str:
        return "%s%s" % (self.client.api_uri, "account/json-rpc/v1")
