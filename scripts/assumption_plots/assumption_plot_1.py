"""
Create a residuals vs fitted diagnostic plot for an OLS model.
"""

import matplotlib.pyplot as plt
from statsmodels.nonparametric.smoothers_lowess import lowess


def plot_residuals_vs_fitted(model, output_file=None):
    """
    Create a Residuals vs Fitted diagnostic plot.

    Parameters
    ----------
    model : statsmodels regression results object
        A fitted statsmodels OLS model.
    output_file : str, optional
        Path where the plot should be saved.

    Returns
    -------
    matplotlib.figure.Figure
        The generated figure.
    """

    # Get fitted values
    fitted_values = model.fittedvalues

    # Get standardized residuals
    influence = model.get_influence()
    standardized_residuals = influence.resid_studentized_internal

    # Create LOWESS smooth
    smooth = lowess(
        standardized_residuals,
        fitted_values,
        frac=2 / 3,
        return_sorted=True
    )

    fig, ax = plt.subplots(figsize=(8, 6))

    ax.scatter(
        fitted_values,
        standardized_residuals,
        alpha=0.7
    )

    # Add LOWESS line
    ax.plot(
        smooth[:, 0],
        smooth[:, 1],
        linewidth=2
    )

    ax.axhline(
        y=0,
        linestyle="--",
        linewidth=1
    )

    ax.set_xlabel("Fitted values")
    ax.set_ylabel("Standardized residuals")
    ax.set_title("Residuals vs Fitted")

    fig.tight_layout()

    if output_file is not None:
        fig.savefig(output_file, dpi=300, bbox_inches="tight")

    return fig