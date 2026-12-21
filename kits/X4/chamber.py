"""Termyar X4 - thermal chamber simulation with on-off, P and PI control."""
from __future__ import annotations

import numpy as np

TAU = 300.0  # s
GAIN = 0.5  # degC per W
AMBIENT = 25.0
P_MAX = 100.0


def simulate(controller, setpoint=60.0, seconds=3600, door_at=1800, door_loss=20.0, dt=1.0):
    """Euler simulation. controller(error, state) -> (power_request, state). Returns (temps, powers)."""
    temp = AMBIENT
    state = {}
    temps, powers = [], []
    for k in range(int(seconds / dt)):
        request, state = controller(setpoint - temp, state)
        power = min(P_MAX, max(0.0, request))
        state["saturated"] = power != request
        loss = door_loss if k * dt >= door_at else 0.0
        temp += dt * (GAIN * (power - loss) - (temp - AMBIENT)) / TAU
        temps.append(temp)
        powers.append(power)
    return np.array(temps), np.array(powers)


def on_off(band=1.0):
    def ctrl(e, s):
        on = s.get("on", False)
        if e > band / 2:
            on = True
        elif e < -band / 2:
            on = False
        return (P_MAX if on else 0.0), {**s, "on": on}
    return ctrl


def p_control(kp):
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def pi_control(kp, ki, anti_windup=False, dt=1.0):
    """PI with optional clamping anti-windup (stop integrating while saturated in the same direction)."""
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def overshoot(temps, setpoint=60.0, until=1800) -> float:
    return max(0.0, float(np.max(temps[:until]) - setpoint))
