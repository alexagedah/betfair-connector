"""
The event_result.py module
"""
from typing import TypedDict


class Event(TypedDict, total=False):
    """
    A dictionary type representing a Betfair Event.

    Attributes
    ----------
    id : str
        The unique id for the event.
    name : str
        The name of the event.
    countryCode : str
        The ISO-2 country code for the event.
    timezone : str
        The timezone in which the event is taking place.
    venue : str
        The venue of the event (horse racing / greyhounds).
    openDate : str
        The scheduled start date and time of the event (ISO 8601, Europe/London
        by default).
    """
    id: str
    name: str
    countryCode: str
    timezone: str
    venue: str
    openDate: str


class EventResult(TypedDict, total=False):
    """
    A dictionary type returned by `listEvents`.

    Attributes
    ----------
    event : Event
        The event.
    marketCount : int
        Count of markets associated with this event.
    """
    event: Event
    marketCount: int
