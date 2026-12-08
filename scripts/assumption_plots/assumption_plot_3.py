"""
Create a scale-location diagnostic plot for an OLS regression model
"""

import matplotlib.pyplot as plt
import numpy as np
import statsmodels.api as sm


def plot_scale_location(model, output_file=None):
    """
    Plot the square root of absolute standardized residuals
    against fitted values

    Parameters
    ----------
    model : statsmodels.regression.linear_model.RegressionResultsWrapper
        Fitted statsmodels OLS regression model.
    output_file : str, optional
        File path where the plot will be saved. If none exist, the plot
        is not saved.

    Returns
    -------
    matplotlib.figure.Figure
        Figure containing the scale-location diagnostic plot.

    Notes
    -----
    A LOWESS smoothing curve is included to help identify patterns
    in the residual spread. A roughly horizontal and evenly spread
    pattern supports the constant-variance assumption.
    """
    fitted_values = model.fittedvalues
    standardized_residuals = model.get_influence().resid_studentized_internal

    scale_location = np.sqrt(np.abs(standardized_residuals))

    lowess = sm.nonparametric.lowess(
        scale_location,
        fitted_values,
        frac=0.6
    )

    fig, ax = plt.subplots()

    ax.scatter(
        fitted_values,
        scale_location,
        alpha=0.7
    )

    ax.plot(
        lowess[:, 0],
        lowess[:, 1],
        linewidth=2
    )

    ax.set_xlabel("Fitted values")
    ax.set_ylabel("√|Standardized residuals|")
    ax.set_title("Scale-Location Plot")

    fig.tight_layout()

    if output_file is not None:
        fig.savefig(output_file, bbox_inches="tight")

    return fig