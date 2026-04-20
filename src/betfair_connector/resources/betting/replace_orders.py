"""
The replace_orders.py module

`replaceOrders` is logically a bulk cancel followed by a bulk place; each
instruction report therefore contains both a cancel report and a place report.
"""
from typing import Literal, TypedDict

from .cancel_execution_report import CancelInstructionReport
from .place_orders import PlaceInstructionReport


class ReplaceInstruction(TypedDict):
    """
    A dictionary type describing a single replace-order instruction.

    Attributes
    ----------
    betId : str
        The id of the bet to replace.
    newPrice : float
        The new price for the replacement order.
    """
    betId: str
    newPrice: float


class ReplaceInstructionReport(TypedDict, total=False):
    """
    A dictionary type returned for each instruction in a replaceOrders response.

    Attributes
    ----------
    status : Literal["SUCCESS", "FAILURE", "TIMEOUT"]
        The status of the instruction.
    errorCode : str
        The error code if ``status`` is not ``SUCCESS``.
    cancelInstructionReport : CancelInstructionReport
        The outcome of the implicit cancel.
    placeInstructionReport : PlaceInstructionReport
        The outcome of the implicit place.
    """
    status: Literal["SUCCESS", "FAILURE", "TIMEOUT"]
    errorCode: str
    cancelInstructionReport: CancelInstructionReport
    placeInstructionReport: PlaceInstructionReport


class ReplaceExecutionReport(TypedDict, total=False):
    """
    A dictionary type returned by `replaceOrders`.

    Attributes
    ----------
    customerRef : str
        The echoed customer reference, if one was supplied.
    status : Literal["SUCCESS", "FAILURE", "PROCESSED_WITH_ERRORS", "TIMEOUT"]
        The overall status of the replace execution.
    errorCode : str
        The error code if ``status`` is not ``SUCCESS``.
    marketId : str
        The market the replacements were for.
    instructionReports : list[ReplaceInstructionReport]
        The per-instruction reports.
    """
    customerRef: str
    status: Literal["SUCCESS", "FAILURE", "PROCESSED_WITH_ERRORS", "TIMEOUT"]
    errorCode: str
    marketId: str
    instructionReports: list[ReplaceInstructionReport]
