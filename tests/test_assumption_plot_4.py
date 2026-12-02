"""
Tests for the residuals-versus-leverage diagnostic plot function.
"""

import os

import matplotlib.pyplot as plt
import numpy as np
import statsmodels.api as sm

from scripts.assumption_plots.assumption_plot_4 import (
    plot_residuals_vs_leverage
)


def create_test_model():
    """Create a simple OLS model for testing."""
    x = np.arange(1, 11)
    y = np.array([2, 4, 5, 8, 10, 11, 13, 16, 18, 20])

    X = sm.add_constant(x)

    return sm.OLS(y, X).fit()


def test_plot_residuals_vs_leverage_returns_figure():
    """Test that the function returns a matplotlib Figure."""
    model = create_test_model()

    fig = plot_residuals_vs_leverage(model)

    assert isinstance(fig, plt.Figure)

    plt.close(fig)


def test_plot_residuals_vs_leverage_saves_file(tmp_path):
    """Test that the function saves a plot when given an output path."""
    model = create_test_model()

    output_file = tmp_path / "residuals_vs_leverage.png"

    fig = plot_residuals_vs_leverage(
        model,
        output_file=str(output_file)
    )

    assert output_file.exists()
    assert os.path.getsize(output_file) > 0

    plt.close(fig)