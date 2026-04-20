"""
The event_type_result.py module
"""
from typing import TypedDict


class EventType(TypedDict):
    """
    A dictionary type representing a Betfair Event Type (sport).

    Attributes
    ----------
    id : str
        The id for the event type (e.g. ``"3503"`` for Snooker).
    name : str
        The name of the event type (e.g. ``"Snooker"``).
    """
    id: str
    name: str


class EventTypeResult(TypedDict, total=False):
    """
    A dictionary type returned by `listEventTypes`.

    Attributes
    ----------
    eventType : EventType
        The event type.
    marketCount : int
        Count of markets associated with this event type.
    """
    eventType: EventType
    marketCount: int
