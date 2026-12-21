import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from clean import clean, fill_missing, minutes_above
from generate import MISSING, SPIKES, make_log


def test_fill_missing_keeps_length_and_removes_nan():
    _, temp, _ = make_log()
    filled = fill_missing(temp)
    assert len(filled) == len(temp) and not np.isnan(filled).any()


def test_all_injected_spikes_found_without_false_alarms():
    _, temp, _ = make_log()
    _, outliers = clean(temp)
    assert set(outliers) == set(SPIKES)


def test_cleaned_signal_close_to_truth():
    _, temp, truth = make_log()
    cleaned, _ = clean(temp)
    assert np.sqrt(np.mean((cleaned - truth) ** 2)) < 0.4


def test_raw_spike_looks_like_excursion_but_clean_data_stays_in_noise_band():
    _, temp, _ = make_log()
    cleaned, _ = clean(temp)
    assert np.nanmax(temp) > 28  # a single sensor spike looks like a serious excursion
    assert minutes_above(fill_missing(temp), 25.5) > 0
    assert minutes_above(cleaned, 25.5) == 0  # after cleaning: only noise around the 25 C peak
