import logging

from .apiclient import APIClient
from .exceptions import BetfairError
from .resources import (
    ExchangePrices,
    MarketBook,
    ClearedOrderSummary,
    ClearedOrderSummaryReport,
    CurrentOrderSummaryReport,
    CurrentOrder,
    Event,
    EventResult,
    EventType,
    PriceSize,
    Runner
)
from . import filters
from . import processing
from .__version__ import __title__, __version__, __author__

# Set default logging handler to avoid "No handler found" warnings.
logging.getLogger(__name__).addHandler(logging.NullHandler())
