from typing import TypedDict

class EventType(TypedDict):
    """_summary_

    Attributes
    ----------
    id: str
        The ID for the event type (e.g, 3503 for Snooker)
    name : 
        The name of the event type (e.g, Snooker)
    """
    id: str
    name: str

class EventTypeResult(TypedDict):
    """

    Attributes
    ----------
    event_type: EventType
    market_count: int
    """
    event_type: EventType
    market_count: int

