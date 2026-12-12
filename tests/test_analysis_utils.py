import pandas as pd
import numpy as np

from analysis_utils.percentages import row_percentages


def test_row_percentages():
    counts = pd.DataFrame({
        "Yes": [3, 1],
        "No": [1, 1]
    })

    expected = pd.DataFrame({
        "Yes": [75.0, 50.0],
        "No": [25.0, 50.0]
    })

    pd.testing.assert_frame_equal(
        row_percentages(counts),
        expected
    )


def test_rows_sum_to_100():
    counts = pd.DataFrame({
        "A": [2, 5, 10],
        "B": [3, 5, 20]
    })

    result = row_percentages(counts)

    assert np.allclose(result.sum(axis=1), 100)


def test_zero_counts():
    counts = pd.DataFrame({
        "A": [0],
        "B": [0]
    })

    assert (row_percentages(counts) == 0).all().all()


def test_preserve_labels():
    counts = pd.DataFrame(
        [[2, 3]],
        index=["Level 1"],
        columns=["Yes", "No"]
    )

    result = row_percentages(counts)

    assert result.index.equals(counts.index)
    assert result.columns.equals(counts.columns)