import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from chamber import AMBIENT, GAIN, P_MAX, overshoot, p_control, pi_control, simulate


def test_open_loop_reaches_75_c():
    temps, _ = simulate(lambda e, s: (P_MAX, s), seconds=3000, door_loss=0)
    assert math.isclose(temps[-1], AMBIENT + GAIN * P_MAX, abs_tol=0.1)


def test_p_control_steady_state_error():
    temps, _ = simulate(p_control(10), door_loss=0)
    assert math.isclose(60 - temps[1799], 35 / 6, abs_tol=0.05)


def test_pi_removes_steady_state_error():
    temps, _ = simulate(pi_control(8, 0.05, anti_windup=True))
    assert abs(60 - temps[1799]) < 0.2


def test_anti_windup_reduces_overshoot():
    plain, _ = simulate(pi_control(8, 0.05))
    clamped, _ = simulate(pi_control(8, 0.05, anti_windup=True))
    assert overshoot(clamped) < overshoot(plain)
