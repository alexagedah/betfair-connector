import pandas as pd


def format_timestamp_column(data: pd.DataFrame, column_name : str) -> pd.DataFrame:
    """
    Formats the 'start_timestamp' column in the given DataFrame to the 
    %Y-%m-%d %H:%M:%S string format.

    Parameters
    ----------
    events : pd.DataFrame
        The DataFrame containing a 'start_timestamp' column that needs to be formatted.

    Returns
    -------
    pd.DataFrame
        The DataFrame with the 'start_timestamp' column formatted as strings in
        the `"%Y-%m-%d %H:%M:%S"` format.
    """
    data.loc[:, column_name] = pd.to_datetime(data.loc[:,column_name]).dt.strftime('%Y-%m-%d %H:%M:%S')
    return data