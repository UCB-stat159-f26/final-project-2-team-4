"""
Create a normal qq plot diagnostic plot for an OLS model.
"""

import matplotlib.pyplot as plt
from scipy import stats


def plot_normal_qq(model, output_file=None):
    """
    Create a Normal Q-Q diagnostic plot.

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

    # Get standardized residuals
    influence = model.get_influence()
    standardized_residuals = influence.resid_studentized_internal

    # Calculate theoretical quantiles and ordered residuals
    theoretical_quantiles, ordered_residuals = stats.probplot(
        standardized_residuals,
        dist="norm",
        fit=False
    )

    # Calculate reference line
    _, (slope, intercept, _) = stats.probplot(
        standardized_residuals,
        dist="norm",
        fit=True
    )

    fig, ax = plt.subplots(figsize=(8, 6))

    # Q-Q points
    ax.scatter(
        theoretical_quantiles,
        ordered_residuals,
        alpha=0.7
    )

    # Reference line
    ax.plot(
        theoretical_quantiles,
        intercept + slope * theoretical_quantiles,
        linewidth=2
    )

    ax.set_xlabel("Theoretical Quantiles")
    ax.set_ylabel("Standardized residuals")
    ax.set_title("Normal Q-Q")

    fig.tight_layout()

    if output_file is not None:
        fig.savefig(
            output_file,
            dpi=300,
            bbox_inches="tight"
        )

    return fig