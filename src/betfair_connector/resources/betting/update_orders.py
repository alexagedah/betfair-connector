"""
The update_orders.py module
"""
from typing import Literal, TypedDict


class UpdateInstruction(TypedDict):
    """
    A dictionary type describing a single update-order instruction. Only the
    persistence type of an unmatched order can be updated.

    Attributes
    ----------
    betId : str
        The id of the bet to update.
    newPersistenceType : Literal["LAPSE", "PERSIST", "MARKET_ON_CLOSE"]
        The new persistence type.
    """
    betId: str
    newPersistenceType: Literal["LAPSE", "PERSIST", "MARKET_ON_CLOSE"]


class UpdateInstructionReport(TypedDict, total=False):
    """
    A dictionary type returned for each instruction in an updateOrders response.

    Attributes
    ----------
    status : Literal["SUCCESS", "FAILURE", "TIMEOUT"]
        The status of the instruction.
    errorCode : str
        The error code if ``status`` is not ``SUCCESS``.
    instruction : UpdateInstruction
        The echoed update instruction.
    """
    status: Literal["SUCCESS", "FAILURE", "TIMEOUT"]
    errorCode: str
    instruction: UpdateInstruction


class UpdateExecutionReport(TypedDict, total=False):
    """
    A dictionary type returned by `updateOrders`.

    Attributes
    ----------
    customerRef : str
        The echoed customer reference, if one was supplied.
    status : Literal["SUCCESS", "FAILURE", "PROCESSED_WITH_ERRORS", "TIMEOUT"]
        The overall status of the update execution.
    errorCode : str
        The error code if ``status`` is not ``SUCCESS``.
    marketId : str
        The market the updates were for.
    instructionReports : list[UpdateInstructionReport]
        The per-instruction reports.
    """
    customerRef: str
    status: Literal["SUCCESS", "FAILURE", "PROCESSED_WITH_ERRORS", "TIMEOUT"]
    errorCode: str
    marketId: str
    instructionReports: list[UpdateInstructionReport]
