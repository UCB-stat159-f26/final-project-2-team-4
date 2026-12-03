import matplotlib
matplotlib.use("Agg")

import numpy as np
import statsmodels.api as sm

from scripts.assumption_plots.assumption_plot_2 import (
    plot_normal_qq
)


def test_plot_normal_qq_returns_figure():
    """Test that the function returns a matplotlib Figure."""

    x = np.arange(1, 11)

    y = np.array([
        2, 4, 5, 7, 8,
        10, 11, 13, 14, 16
    ])

    X = sm.add_constant(x)

    model = sm.OLS(y, X).fit()

    fig = plot_normal_qq(model)

    assert fig is not None
    assert len(fig.axes) == 1


def test_plot_normal_qq_saves_file(tmp_path):
    """Test that the function can save the plot to a file."""

    x = np.arange(1, 11)

    y = np.array([
        2, 4, 5, 7, 8,
        10, 11, 13, 14, 16
    ])

    X = sm.add_constant(x)

    model = sm.OLS(y, X).fit()

    output_file = tmp_path / "normal_qq.png"

    plot_normal_qq(
        model,
        output_file=output_file
    )

    assert output_file.exists()