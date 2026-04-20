import logging

from .apiclient import APIClient
from .exceptions import BetfairError
from .resources import (
    ClearedOrderSummary,
    ClearedOrderSummaryReport,
    CurrentOrder,
    CurrentOrderSummaryReport,
    Event,
    EventResult,
    EventType,
    ExchangePrices,
    MarketBook,
    PriceSize,
    Runner,
)
from . import filters
from . import processing
from . import resources
from .__version__ import __title__, __version__, __author__

__all__ = [
    "APIClient",
    "BetfairError",
    "ClearedOrderSummary",
    "ClearedOrderSummaryReport",
    "CurrentOrder",
    "CurrentOrderSummaryReport",
    "Event",
    "EventResult",
    "EventType",
    "ExchangePrices",
    "MarketBook",
    "PriceSize",
    "Runner",
    "filters",
    "processing",
    "resources",
    "__title__",
    "__version__",
    "__author__",
]

# Set default logging handler to avoid "No handler found" warnings.
logging.getLogger(__name__).addHandler(logging.NullHandler())
