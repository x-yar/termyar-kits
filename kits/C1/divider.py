"""Termyar C1 - nodal analysis, loaded divider and tolerance analysis."""
from __future__ import annotations

import numpy as np

E24 = [1.0, 1.1, 1.2, 1.3, 1.5, 1.6, 1.8, 2.0, 2.2, 2.4, 2.7, 3.0, 3.3, 3.6, 3.9, 4.3, 4.7, 5.1, 5.6, 6.2, 6.8, 7.5, 8.2, 9.1]


def nodal(n_nodes: int, resistors, currents) -> np.ndarray:
    """Solve G v = i. resistors: [(a, b, ohm)] with node 0 = ground; currents: {node: amps injected}."""
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def thevenin(vin: float, r1: float, r2: float) -> tuple[float, float]:
    """(V_th, R_th) of a divider: r1 from vin to output, r2 from output to ground."""
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def loaded_output(vin: float, r1: float, r2: float, r_load: float) -> float:
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def nearest_e24(value: float) -> float:
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def worst_case(vin, r1, r2, r_load, tol=0.01) -> tuple[float, float]:
    """(min, max) loaded output over all resistor tolerance corners."""
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def monte_carlo(vin, r1, r2, r_load, tol=0.01, n=1000, seed=1) -> np.ndarray:
    """Loaded outputs with resistors uniform within ±tol."""
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")
