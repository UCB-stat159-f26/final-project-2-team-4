import matplotlib
matplotlib.use("Agg")

import numpy as np
import statsmodels.api as sm

from scripts.assumption_plots.assumption_plot_1 import (
    plot_residuals_vs_fitted
)


def test_plot_residuals_vs_fitted_returns_figure():
    """Test that the function returns a matplotlib Figure."""

    x = np.arange(1, 11)
    y = np.array([2, 4, 5, 7, 8, 10, 11, 13, 14, 16])

    X = sm.add_constant(x)
    model = sm.OLS(y, X).fit()

    fig = plot_residuals_vs_fitted(model)

    assert fig is not None
    assert len(fig.axes) == 1


def test_plot_residuals_vs_fitted_saves_file(tmp_path):
    """Test that the function can save the plot to a file."""

    x = np.arange(1, 11)
    y = np.array([2, 4, 5, 7, 8, 10, 11, 13, 14, 16])

    X = sm.add_constant(x)
    model = sm.OLS(y, X).fit()

    output_file = tmp_path / "residuals_vs_fitted.png"

    plot_residuals_vs_fitted(
        model,
        output_file=output_file
    )

    assert output_file.exists()