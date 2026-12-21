import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from power_budget import Mode, average_current_ma, battery_life_hours, improvement, share_of_consumption

REFERENCE = [Mode("sleep", 0.5, 0.95, "ref"), Mode("active", 25, 0.05, "ref")]


def test_average_current_reference():
    assert math.isclose(average_current_ma(REFERENCE), 1.725, rel_tol=1e-9)


def test_life_reference_case():
    # 300 mAh, 80 % usable -> about 139 h
    assert math.isclose(battery_life_hours(300, REFERENCE), 139.13, rel_tol=1e-3)


def test_duties_must_sum_to_one():
    bad = [Mode("sleep", 0.5, 0.9, "ref"), Mode("active", 25, 0.05, "ref")]
    try:
        average_current_ma(bad)
    except ValueError:
        return
    raise AssertionError("expected ValueError for duty cycles that do not sum to 1")


def test_shares_sum_to_one_and_active_dominates_here():
    shares = share_of_consumption(REFERENCE)
    assert math.isclose(sum(shares.values()), 1)
    assert shares["active"] > shares["sleep"]


def test_halving_active_current_beats_halving_sleep_in_reference():
    assert improvement(300, REFERENCE, "active", 0.5) > improvement(300, REFERENCE, "sleep", 0.5)
