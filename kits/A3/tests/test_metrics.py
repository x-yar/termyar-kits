import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from signalkit import ac_rms, count_crossings, crest_factor, frequency, mean, peak_to_peak, rms

FS = 5000
T = np.arange(FS) / FS  # exactly 1 s -> 50 full periods of 50 Hz
SINE = 5 * np.sin(2 * np.pi * 50 * T)
SQUARE = np.where(np.sin(2 * np.pi * 50 * T + 1e-9) >= 0, 5.0, -5.0)
TRI = 5 * (2 / np.pi) * np.arcsin(np.sin(2 * np.pi * 50 * T))


def close(a, b, tol=2e-3):
    return math.isclose(a, b, rel_tol=tol, abs_tol=tol)


def test_rms_analytic():
    assert close(rms(SINE), 5 / math.sqrt(2))
    assert close(rms(SQUARE), 5)
    assert close(rms(TRI), 5 / math.sqrt(3))


def test_crest_factors():
    assert close(crest_factor(SINE), math.sqrt(2))
    assert close(crest_factor(SQUARE), 1)
    assert close(crest_factor(TRI), math.sqrt(3))


def test_dc_and_ac_split():
    x = SINE + 2
    assert close(mean(x), 2)
    assert close(ac_rms(x), 5 / math.sqrt(2))
    assert close(rms(x), math.sqrt(4 + 12.5))


def test_peak_to_peak_and_dc_only():
    assert close(peak_to_peak(SINE), 10)
    assert close(ac_rms(np.full(100, 3.3)), 0)


def test_frequency_within_0_1_percent():
    assert abs(frequency(SINE, FS) - 50) / 50 < 1e-3


def test_hysteresis_rejects_noise_crossings():
    rng = np.random.default_rng(1)
    noisy = np.sin(2 * np.pi * 5 * T - np.pi / 2) + rng.normal(0, 0.1, T.size)  # starts at -1
    assert count_crossings(noisy, 0, 0) > 5
    assert count_crossings(noisy, 0, 0.8) == 5


def test_empty_and_nan_raise_clear_errors():
    for bad in ([], [1.0, float("nan")]):
        try:
            rms(bad)
        except ValueError:
            continue
        raise AssertionError("expected ValueError")
