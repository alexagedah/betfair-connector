"""
The cancel_execution_report.py module
"""
from typing import Literal, TypedDict


class CancelInstruction(TypedDict, total=False):
    """
    A dictionary type describing a single cancel-order instruction.

    Attributes
    ----------
    betId : str
        The id of the bet to cancel.
    sizeReduction : float
        Optional. Partial-cancel the bet by this amount; omit to cancel in full.
    """
    betId: str
    sizeReduction: float


class CancelInstructionReport(TypedDict, total=False):
    """
    A dictionary type returned for each instruction in a cancelOrders response.

    Attributes
    ----------
    status : Literal["SUCCESS", "FAILURE", "TIMEOUT"]
        The status of the instruction.
    errorCode : str
        The error code if ``status`` is not ``SUCCESS``.
    instruction : CancelInstruction
        The echoed cancel instruction.
    sizeCancelled : float
        The size successfully cancelled.
    cancelledDate : str
        The date, to the second, the cancel was processed (ISO 8601).
    """
    status: Literal["SUCCESS", "FAILURE", "TIMEOUT"]
    errorCode: str
    instruction: CancelInstruction
    sizeCancelled: float
    cancelledDate: str


class CancelExecutionReport(TypedDict, total=False):
    """
    A dictionary type returned by `cancelOrders`.

    Attributes
    ----------
    customerRef : str
        The echoed customer reference, if one was supplied.
    status : Literal["SUCCESS", "FAILURE", "PROCESSED_WITH_ERRORS", "TIMEOUT"]
        The overall status of the cancel execution.
    errorCode : str
        The error code if ``status`` is not ``SUCCESS``.
    marketId : str
        The market the cancels were for.
    instructionReports : list[CancelInstructionReport]
        The per-instruction reports.
    """
    customerRef: str
    status: Literal["SUCCESS", "FAILURE", "PROCESSED_WITH_ERRORS", "TIMEOUT"]
    errorCode: str
    marketId: str
    instructionReports: list[CancelInstructionReport]
