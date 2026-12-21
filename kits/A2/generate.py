"""Termyar A2 - generate the synthetic cold-storage log (provided, do not edit the model).

python generate.py  ->  data/log.csv
"""
from pathlib import Path

import numpy as np

SEED = 42
N = 144  # 24 h, one sample every 10 minutes
SPIKES = {20: +6.0, 75: -6.0, 118: +6.0}
MISSING = [7, 33, 61, 90, 131]


def make_log(seed: int = SEED):
    rng = np.random.default_rng(seed)
    t_h = np.arange(N) / 6
    truth = 22 + 3 * np.sin(2 * np.pi * (t_h - 9) / 24)
    temp = truth + rng.normal(0, 0.3, N)
    for i, jump in SPIKES.items():
        temp[i] += jump
    temp[MISSING] = np.nan
    return t_h, temp, truth


if __name__ == "__main__":
    t_h, temp, _ = make_log()
    out = Path(__file__).parent / "data"
    out.mkdir(exist_ok=True)
    np.savetxt(out / "log.csv", np.column_stack([t_h, temp]), delimiter=",", header="hour,temp_c", comments="", fmt="%.4f")
    print("wrote", out / "log.csv")
