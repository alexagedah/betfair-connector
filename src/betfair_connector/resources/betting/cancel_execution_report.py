"""
The current_orders.py module
"""
# Imports
# Standard Library
from typing import Literal, TypedDict

class CancelExecutionReport(TypedDict):
    """
    Represents the report returned from the API after cancelling orders
    
    Attributes
    ---------
    status: Literal["SUCCESS","FAILURE"]
    instructionReports: list
    """
    status: Literal["SUCCESS","FAILURE"]
    instructionReports: list
