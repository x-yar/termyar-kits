import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ntc import adc_code, build_lut, lut_temperature, r_ntc, resolution_c_per_lsb, v_node


def test_beta_model_reference_points():
    assert math.isclose(float(r_ntc(25)), 10_000, rel_tol=1e-9)
    assert math.isclose(float(r_ntc(0)), 33_600, rel_tol=0.01)
    assert math.isclose(float(r_ntc(100)), 698, rel_tol=0.01)


def test_midpoint_voltage_and_code():
    assert math.isclose(float(v_node(25, 10_000)), 1.65, rel_tol=1e-9)
    assert int(adc_code(1.65)) in (2047, 2048)


def test_lut_error_below_0_1_c_over_range():
    lut = build_lut(10_000, step=2)
    temps = np.linspace(0, 80, 801)
    est = lut_temperature(adc_code(v_node(temps, 10_000)), lut)
    assert np.max(np.abs(est - temps)) < 0.1


def test_resolution_degrades_at_the_hot_end():
    r25 = float(resolution_c_per_lsb(25, 10_000))
    r80 = float(resolution_c_per_lsb(80, 10_000))
    assert 0.015 < r25 < 0.03
    assert r80 > 3 * r25
