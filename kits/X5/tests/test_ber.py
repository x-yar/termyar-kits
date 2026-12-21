import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ber import ber_theory_bpsk, bits_needed, simulate_bpsk


def test_theory_reference_points():
    assert math.isclose(ber_theory_bpsk(6), 2.39e-3, rel_tol=0.02)
    assert ber_theory_bpsk(9.6) < 1.1e-5


def test_simulation_matches_theory_within_statistics():
    n = bits_needed(ber_theory_bpsk(4), errors=400)
    ber, errors = simulate_bpsk(4, n, seed=3)
    expected = ber_theory_bpsk(4)
    # about 5 sigma of a Poisson count with ~400 expected errors
    assert abs(errors - expected * n) < 5 * math.sqrt(expected * n)


def test_short_tests_cannot_prove_low_ber():
    ber, errors = simulate_bpsk(9.6, 1000, seed=1)
    assert errors == 0  # zero errors in 1000 bits says almost nothing about 1e-5
    assert bits_needed(1e-5) == 10_000_000
