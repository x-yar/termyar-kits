import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from divider import loaded_output, monte_carlo, nearest_e24, nodal, thevenin, worst_case


def test_nodal_matches_divider():
    # 24 V source with 68k (Norton: 24/68k into node 1 with 68k to ground) and 10k to ground
    v = nodal(1, [(1, 0, 68e3), (1, 0, 10e3)], {1: 24 / 68e3})
    assert math.isclose(v[0], 24 * 10 / 78, rel_tol=1e-9)


def test_reference_numbers():
    vth, rth = thevenin(24, 68e3, 10e3)
    assert round(vth, 3) == 3.077 and round(rth) == 8718
    assert round(loaded_output(24, 68e3, 10e3, 100e3), 3) == 2.830


def test_e24():
    assert nearest_e24(62_700) == 62_000
    assert nearest_e24(9_400) == 9_100


def test_worst_case_contains_monte_carlo():
    lo, hi = worst_case(24, 68e3, 10e3, 1e9)
    mc = monte_carlo(24, 68e3, 10e3, 1e9)
    assert lo <= mc.min() and mc.max() <= hi
