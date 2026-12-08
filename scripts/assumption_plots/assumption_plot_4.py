"""
Create a residuals-versus-leverage diagnostic plot for an OLS model.
"""

import matplotlib.pyplot as plt
import statsmodels.api as sm


def plot_residuals_vs_leverage(model, output_file=None):
    """
    Plot standardized residuals against leverage values.

    Parameters
    ----------
    model : statsmodels.regression.linear_model.RegressionResultsWrapper
        Fitted statsmodels OLS regression model.
    output_file : str, optional
        File path where the plot will be saved. If None, the plot
        is not saved.

    Returns
    -------
    matplotlib.figure.Figure
        Figure containing the residuals-versus-leverage plot.

    Notes
    -----
    The plot helps identify observations that may have unusually
    high leverage or influence on the fitted regression model.
    Cook's distance contours are included to help identify
    potentially influential observations (also kept for consistency with R).
    """
    influence = model.get_influence()

    leverage = influence.hat_matrix_diag
    standardized_residuals = influence.resid_studentized_internal
    cooks_distance = influence.cooks_distance[0]

    fig, ax = plt.subplots()

    scatter = ax.scatter(
        leverage,
        standardized_residuals,
        c=cooks_distance,
        alpha=0.7
    )

    ax.axhline(0, linewidth=1)

    ax.set_xlabel("Leverage")
    ax.set_ylabel("Standardized residuals")
    ax.set_title("Residuals vs. Leverage")

    fig.colorbar(
        scatter,
        ax=ax,
        label="Cook's distance"
    )

    fig.tight_layout()

    if output_file is not None:
        fig.savefig(output_file, bbox_inches="tight")

    return fig