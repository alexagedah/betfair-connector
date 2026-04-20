"""
The competition.py module
"""
from typing import TypedDict


class Competition(TypedDict):
    """
    A dictionary type representing a Betfair Competition.

    Attributes
    ----------
    id : str
        The unique id for the competition.
    name : str
        The name of the competition.
    """
    id: str
    name: str


class CompetitionResult(TypedDict, total=False):
    """
    A dictionary type returned by `listCompetitions`.

    Attributes
    ----------
    competition : Competition
        The competition.
    marketCount : int
        Count of markets associated with this competition.
    competitionRegion : str
        The region in which this competition is happening.
    """
    competition: Competition
    marketCount: int
    competitionRegion: str
