"""
The current_orders.py module
"""
# Imports
# Standard Library
from typing import TypedDict

class Event(TypedDict):
    """

    Attributes
    ----------
    id : str
        The unique id for the event
    name : str
        The name of the event
    countryCode : str
        The ISO-2 code for the event. 
    timezone : str
        This is timezone in which the event is taking place.
    venue : str
    openDate : str
        The scheduled start date and time of the event. This is Europe/London
        (GMT) by default
    """
    id: str
    name: str
    countryCode: str
    timezone: str
    venue: str
    openDate: str

class EventResult(TypedDict):
    """

    Attributes
    ----------
    event : Event
    marketCount: int
        Count of markets associated with this event
    """
    event: Event
    marketCount: int
