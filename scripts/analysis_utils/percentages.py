import pandas as pd


def row_percentages(counts: pd.DataFrame) -> pd.DataFrame:
    """
    Convert a table of counts into row-wise percentages.

    Parameters
    ----------
    counts : pd.DataFrame
        A DataFrame containing nonnegative numerical counts.

    Returns
    -------
    pd.DataFrame
        Percentages that sum to 100 within each nonempty row.
        Rows with a total of zero are returned as zeros.
    """
    totals = counts.sum(axis=1)
    totals = totals.replace(0, float("nan"))

    return counts.div(totals, axis=0).mul(100).fillna(0)