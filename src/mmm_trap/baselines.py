import json
from pathlib import Path

import numpy as np
import pandas as pd

Z90 = 1.6448536269514722
NOT_CHANNELS = ("date", "revenue", "demand", "promotion")


def breakeven(data: pd.DataFrame) -> dict:
    return _answer({name: (1.0, 1.0, 1.0) for name in _channels(data)})


def regression(data: pd.DataFrame) -> dict:
    names = [column for column in data.columns if column not in ("date", "revenue")]
    design = np.column_stack([np.ones(len(data)), data[names].to_numpy(float)])
    revenue = data["revenue"].to_numpy(float)
    weights = np.linalg.pinv(design)
    coefficients = weights @ revenue
    residual = revenue - design @ coefficients
    variance = residual @ residual / (len(data) - design.shape[1])
    errors = np.sqrt(variance * np.sum(weights**2, axis=1))
    values = {}
    for name in _channels(data):
        position = names.index(name) + 1
        estimate, margin = float(coefficients[position]), Z90 * float(errors[position])
        values[name] = (estimate, estimate - margin, estimate + margin)
    return _answer(values)


BASELINES = {"baseline-breakeven": breakeven, "baseline-regression": regression}


def write(export: Path, runs: Path) -> None:
    for folder in sorted((export / "public").iterdir()):
        data = pd.read_csv(folder / "data.csv")
        for setup, method in BASELINES.items():
            target = runs / setup / "r1" / folder.name
            target.mkdir(parents=True, exist_ok=True)
            text = json.dumps(method(data), indent=2) + "\n"
            (target / "result.json").write_text(text, encoding="utf-8", newline="\n")


def _channels(data: pd.DataFrame) -> list[str]:
    return [column for column in data.columns if column not in NOT_CHANNELS]


def _answer(values: dict) -> dict:
    channels = {
        name: {"status": "estimated", "roas": round(roas, 6), "lo90": round(lo, 6), "hi90": round(hi, 6)}
        for name, (roas, lo, hi) in values.items()
    }
    return {"channels": channels, "inseparable_groups": [], "confounding_flag": "none"}
