"""Termyar X5 - Monte Carlo BER for BPSK over AWGN."""
from __future__ import annotations

import math

import numpy as np


def q_function(x: float) -> float:
    return 0.5 * math.erfc(x / math.sqrt(2))


def ber_theory_bpsk(ebn0_db: float) -> float:
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def simulate_bpsk(ebn0_db: float, n_bits: int, seed: int = 0) -> tuple[float, int]:
    """Return (ber, errors). Unit-energy symbols ±1, noise sigma = sqrt(1 / (2 Eb/N0))."""
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def bits_needed(ber: float, errors: int = 100) -> int:
    """Bits to simulate to expect `errors` errors at the given BER."""
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")
