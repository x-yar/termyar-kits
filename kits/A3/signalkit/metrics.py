"""Termyar A3 - signal metrics. Every function must handle empty input and NaN explicitly."""
from __future__ import annotations

import numpy as np


def _clean(x) -> np.ndarray:
    x = np.asarray(x, float)
    if x.size == 0:
        raise ValueError("empty signal")
    if np.isnan(x).any():
        raise ValueError("signal contains NaN; clean it first")
    return x


def mean(x) -> float:
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def rms(x) -> float:
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def ac_rms(x) -> float:
    """RMS after removing the DC (mean) component."""
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def peak_to_peak(x) -> float:
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def crest_factor(x) -> float:
    """max |x| / RMS."""
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def count_crossings(x, level: float = 0.0, hysteresis: float = 0.0) -> int:
    """Rising crossings of `level`; arm below level - h/2, trigger above level + h/2."""
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def frequency(x, fs: float, hysteresis: float = 0.0) -> float:
    """Frequency from interpolated rising zero crossings of the AC component."""
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")
