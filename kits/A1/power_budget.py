"""Termyar A1 - battery power budget model.

Fill in every function marked TODO, then run:  pytest -q
Edit data/modes.csv with YOUR device: every row needs a source
(datasheet page, measurement, or an explicit assumption).
"""
from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Mode:
    name: str
    current_ma: float  # average current in this mode, mA
    duty: float  # fraction of time spent in this mode, 0..1
    source: str  # where the number comes from


def load_modes(path: str | Path) -> list[Mode]:
    with open(path, newline="", encoding="utf-8") as f:
        return [
            Mode(r["mode"], float(r["current_ma"]), float(r["duty"]), r["source"])
            for r in csv.DictReader(f)
        ]


def average_current_ma(modes: list[Mode]) -> float:
    """Duty-weighted average current. Raise ValueError if duties do not sum to 1."""
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def battery_life_hours(capacity_mah: float, modes: list[Mode], usable: float = 0.8) -> float:
    """Hours of operation from usable capacity and the average current."""
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def share_of_consumption(modes: list[Mode]) -> dict[str, float]:
    """Fraction of the total charge consumed by each mode (sums to 1)."""
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


def improvement(capacity_mah: float, modes: list[Mode], mode: str, factor: float, usable: float = 0.8) -> float:
    """Relative life gain (0.25 = +25 %) if the current of `mode` is multiplied by `factor`."""
    # TODO: implement (see README and tests)
    raise NotImplementedError("TODO")


if __name__ == "__main__":
    modes = load_modes(Path(__file__).parent / "data" / "modes.csv")
    life = battery_life_hours(300, modes)
    print(f"average current: {average_current_ma(modes):.3f} mA")
    print(f"battery life:    {life:.1f} h ({life / 24:.1f} days)")
    for name, share in share_of_consumption(modes).items():
        print(f"  {name:10s} {share:6.1%} of consumption")
