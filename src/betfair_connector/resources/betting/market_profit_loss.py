"""
The market_profit_loss.py module
"""
from typing import TypedDict


class RunnerProfitAndLoss(TypedDict, total=False):
    """
    A dictionary type representing profit/loss for a single runner.

    Attributes
    ----------
    selectionId : int
        The unique id for the selection.
    ifWin : float
        The profit or loss if the selection wins.
    ifLose : float
        The profit or loss if the selection loses.
    ifPlace : float
        The profit or loss if the selection is placed (each-way only).
    """
    selectionId: int
    ifWin: float
    ifLose: float
    ifPlace: float


class MarketProfitAndLoss(TypedDict, total=False):
    """
    A dictionary type returned by `listMarketProfitAndLoss`.

    Attributes
    ----------
    marketId : str
        The unique id for the market.
    commissionApplied : float
        Commission applied to the profit/loss, if requested.
    profitAndLosses : list[RunnerProfitAndLoss]
        The profit/loss for each runner in the market.
    """
    marketId: str
    commissionApplied: float
    profitAndLosses: list[RunnerProfitAndLoss]
