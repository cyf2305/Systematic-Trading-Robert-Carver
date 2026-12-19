"""Smoke test: proves the environment and the src package are wired up."""

import sys

import numpy as np
import pandas as pd


def test_python_version() -> None:
    assert sys.version_info >= (3, 11)


def test_src_is_importable() -> None:
    import src  # noqa: F401  (fails if `pip install -e .` was skipped)


def test_pandas_basics() -> None:
    # A tiny price series: returns should be exactly +10% then -10%.
    prices = pd.Series([100.0, 110.0, 99.0])
    returns = prices.pct_change().dropna()
    assert np.allclose(returns.to_numpy(), [0.10, -0.10])
