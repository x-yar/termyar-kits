"""Termyar A2 - robust cleaning and analysis. Fill in the TODOs, then: pytest -q"""
from __future__ import annotations

import numpy as np


def fill_missing(x: np.ndarray) -> np.ndarray:
    """Linear interpolation over NaN samples (keeps the time axis intact)."""
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def find_outliers(x: np.ndarray, window: int = 13, k: float = 5.0) -> np.ndarray:
    """Indices where |x - rolling median| > k * 1.4826 * rolling MAD (centered window).

    Small windows estimate the MAD poorly and flag ordinary noise; justify your choice in the report.
    """
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def minutes_above(x: np.ndarray, threshold: float, step_min: float = 10) -> float:
    """Total minutes the signal spends strictly above `threshold`."""
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def clean(x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Fill gaps, replace outliers by interpolation. Returns (clean_signal, outlier_indices)."""
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")
