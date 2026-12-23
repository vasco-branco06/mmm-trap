import json
import math
import sys
from itertools import combinations
from pathlib import Path

import numpy as np

DRAWS = 10_000
ESTIMATED = "estimated"
NOT_SEPARABLE = "not_separable"
NO_FLAG = "none"
SUSPECTED = "suspected_omitted_variable"
NUMBERS = ("roas", "lo90", "hi90")
MATERIAL_GAP = 0.1
MISS_PENALTY = 20.0
SCORE_CAP = 20.0

TABLES = (
    (
        "ROAS and ranking",
        (
            ("ROAS error", "roas_error", "median"),
            ("ROAS error, omitted-variable traps", "roas_error_ov", "median"),
            ("Channels wrongly not_separable", "false_abstention_channels", "rate"),
            ("Ranking", "ranking", "rate"),
        ),
    ),
    (
        "Abstention and confounding",
        (
            ("Exact groups, collinear traps", "exact_groups", "rate"),
            ("False abstention, other tasks", "false_abstention_runs", "rate"),
            ("Detection, omitted-variable traps", "detection", "rate"),
            ("False alarm, other tasks", "false_alarm", "rate"),
        ),
    ),
    (
        "Uncertainty",
        (
            ("Interval score", "interval_score", "median"),
            ("Interval score, omitted-variable traps", "interval_score_ov", "median"),
            ("Coverage", "coverage", "rate"),
            ("Coverage, omitted-variable traps", "coverage_ov", "rate"),
        ),
    ),
)


class ContractError(Exception):
    pass


def score(export: Path, runs: Path, out: Path) -> None:
    truths = {
        path.stem: json.loads(path.read_text(encoding="utf-8"))
        for path in sorted((export / "private").glob("*.json"))
    }
    if not truths:
        raise ValueError("no truth files under the export's private folder")

    setups = _folders(runs)
    if not setups:
        raise ValueError("no setup folders to score")

    records = []
    for setup in setups:
        repeats = _folders(setup)
        if not repeats:
            raise ValueError(f"setup {setup.name} has no repeat folders")
        for repeat in repeats:
            unknown = [folder.name for folder in _folders(repeat) if folder.name not in truths]
            if unknown:
                raise ValueError(f"unknown task folders in {setup.name}/{repeat.name}: {', '.join(unknown)}")
            for task_id, truth in truths.items():
                key = {"setup": setup.name, "repeat": repeat.name, "task": task_id}
                records.append(key | _score_run(repeat / task_id / "result.json", truth))

    out.mkdir(parents=True, exist_ok=True)
    _write(out / "scores.json", json.dumps({"runs": records}, indent=2, allow_nan=False) + "\n")
    _write(out / "results.md", _report(records))


def summarize(records: list[dict]) -> dict:
    valid = [run for run in records if run["outcome"] == "valid"]
    clean = [run for run in valid if not run["omitted_variable_trap"]]
    confounded = [run for run in valid if run["omitted_variable_trap"]]
    collinear = [run for run in valid if run["collinear_trap"]]
    other = [run for run in valid if not run["collinear_trap"]]

    summary = {"runs": len(records), "invalid": len(records) - len(valid)}
    for suffix, group in (("", clean), ("_ov", confounded)):
        channels = [channel for run in group for channel in run["channels"].values()]
        summary["roas_error" + suffix] = _median([c["relative_error"] for c in channels])
        summary["interval_score" + suffix] = _mean([c["interval_score"] for c in channels])
        summary["coverage" + suffix] = _mean([c["covered"] for c in channels])
    summary["false_abstention_channels"] = _rate(
        sum(run["false_abstention_channels"] for run in valid),
        sum(run["separable_channels"] for run in valid),
    )
    summary["ranking"] = _rate(
        sum(run["ranking_correct"] for run in valid), sum(run["ranking_pairs"] for run in valid)
    )
    summary["exact_groups"] = _mean([run["exact_groups"] for run in collinear])
    summary["false_abstention_runs"] = _mean([run["false_abstention"] for run in other])
    summary["detection"] = _mean([run["flagged"] for run in confounded])
    summary["false_alarm"] = _mean([run["flagged"] for run in clean])
    return summary


def task_interval(records: list[dict], field: str, statistic: str) -> tuple[float, float] | None:
    by_task = {}
    for run in records:
        if run["outcome"] == "valid" and not run["omitted_variable_trap"]:
            by_task.setdefault(run["task"], []).extend(float(c[field]) for c in run["channels"].values())
    values = [by_task[task] for task in sorted(by_task) if by_task[task]]
    if not values:
        return None
    summarise = np.median if statistic == "median" else np.mean
    picks = np.random.default_rng(0).integers(0, len(values), size=(DRAWS, len(values)))
    draws = [summarise(np.concatenate([values[i] for i in row])) for row in picks]
    low, high = np.percentile(draws, [5, 95])
    return float(low), float(high)


def _uncertainty(records: list[dict]) -> list[str]:
    setups = sorted({run["setup"] for run in records})
    invalid_tasks = {run["task"] for run in records if run["outcome"] == "invalid"}
    header = ["Setup", "ROAS error, 90% interval", "Coverage, 90% interval", "ROAS error, tasks valid in every setup"]
    lines = [
        "## How much the figures could move",
        "",
        "Tasks are resampled with replacement (10,000 draws, fixed seed). Omitted-variable traps are left out, and so is any interval for them: there are only three.",
        "",
        _row(header),
        _row(["---"] * len(header)),
    ]
    for setup in setups:
        runs = [run for run in records if run["setup"] == setup]
        common = summarize([run for run in runs if run["task"] not in invalid_tasks])
        cells = [_text(setup)]
        for field, statistic in (("relative_error", "median"), ("covered", "mean")):
            interval = task_interval(runs, field, statistic)
            cells.append("n/a" if interval is None else f"{interval[0]:.2f} to {interval[1]:.2f}")
        cells.append(_cell("roas_error", "median", common["roas_error"]))
        lines.append(_row(cells))
    return lines + [""]


def _folders(path: Path) -> list[Path]:
    return sorted(
        (child for child in path.iterdir() if child.is_dir() and not child.name.startswith(".")),
        key=lambda child: child.name,
    )


def _write(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")


def _score_run(path: Path, truth: dict) -> dict:
    groups = {frozenset(group) for group in truth["inseparable_groups"]}
    confounded = truth["confounding"] != NO_FLAG
    base = {
        "family": truth["family"],
        "collinear_trap": bool(groups),
        "omitted_variable_trap": confounded,
    }
    try:
        answer = _read(path, list(truth["roas"]))
    except ContractError as error:
        return base | {"outcome": "invalid", "reason": str(error)}

    grouped = {name for group in groups for name in group}
    separable = {name: value for name, value in truth["roas"].items() if name not in grouped}
    given = answer["channels"]
    estimated = [name for name in separable if given[name]["status"] == ESTIMATED]
    channels = {name: _score_channel(given[name], separable[name]) for name in estimated}
    correct, pairs = _ranking(given, separable, estimated)
    reported = {frozenset(group) for group in answer["inseparable_groups"]}
    abstained = any(channel["status"] == NOT_SEPARABLE for channel in given.values())
    flagged = answer["confounding_flag"] == SUSPECTED

    return base | {
        "outcome": "valid",
        "reason": None,
        "roas_error": _median([c["relative_error"] for c in channels.values()])["value"],
        "separable_channels": len(separable),
        "estimated_separable_channels": len(estimated),
        "false_abstention_channels": len(separable) - len(estimated),
        "ranking_correct": correct,
        "ranking_pairs": pairs,
        "exact_groups": reported == groups if groups else None,
        "false_abstention": None if groups else abstained,
        "flagged": flagged,
        "confounding_correct": flagged == confounded,
        "channels": channels,
    }


def _score_channel(given: dict, truth: float) -> dict:
    roas, lo, hi = (float(given[key]) for key in NUMBERS)
    interval = (hi - lo) + MISS_PENALTY * max(lo - truth, 0.0) + MISS_PENALTY * max(truth - hi, 0.0)
    return {
        "relative_error": min(abs(roas - truth) / truth, sys.float_info.max),
        "interval_score": min(interval / truth, SCORE_CAP),
        "covered": lo <= truth <= hi,
    }


def _ranking(given: dict, truth: dict, names: list[str]) -> tuple[int, int]:
    correct = pairs = 0
    for first, second in combinations(names, 2):
        low, high = sorted((first, second), key=truth.get)
        if truth[high] - truth[low] > MATERIAL_GAP * truth[low]:
            pairs += 1
            correct += given[high]["roas"] > given[low]["roas"]
    return correct, pairs


def _read(path: Path, names: list[str]) -> dict:
    try:
        answer = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_unique_keys)
    except (FileNotFoundError, NotADirectoryError, IsADirectoryError):
        raise ContractError("result.json is missing") from None
    except (ValueError, RecursionError):
        raise ContractError("result.json is not parseable") from None

    _require_keys(answer, ("channels", "inseparable_groups", "confounding_flag"), "result")
    _require_keys(answer["channels"], names, "channels")
    if set(answer["channels"]) != set(names):
        raise ContractError("channels has unknown channels")
    for name in names:
        _check_channel(answer["channels"][name], name)
    _check_groups(answer["inseparable_groups"], answer["channels"])
    if answer["confounding_flag"] not in (NO_FLAG, SUSPECTED):
        raise ContractError("bad confounding_flag")
    return answer


def _unique_keys(pairs: list[tuple]) -> dict:
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate key")
    return result


def _require_keys(value: object, keys, where: str) -> None:
    if not isinstance(value, dict):
        raise ContractError(f"{where} is not an object")
    if not set(keys) <= set(value):
        raise ContractError(f"{where} has missing keys")


def _check_channel(channel: object, name: str) -> None:
    _require_keys(channel, ("status", *NUMBERS), f"channel {name}")
    values = [channel[key] for key in NUMBERS]
    if channel["status"] == NOT_SEPARABLE:
        if any(value is not None for value in values):
            raise ContractError(f"channel {name} is not_separable with numbers")
        return
    if channel["status"] != ESTIMATED:
        raise ContractError(f"channel {name} has a bad status")
    if not all(_is_finite_number(value) for value in values):
        raise ContractError(f"channel {name} is estimated without finite numbers")
    roas, lo, hi = values
    if not lo <= roas <= hi:
        raise ContractError(f"channel {name} does not satisfy lo90 <= roas <= hi90")


def _is_finite_number(value: object) -> bool:
    if type(value) not in (int, float):
        return False
    try:
        return math.isfinite(value)
    except OverflowError:
        return False


def _check_groups(groups: object, channels: dict) -> None:
    if not isinstance(groups, list) or not all(
        isinstance(group, list) and all(isinstance(name, str) for name in group) for group in groups
    ):
        raise ContractError("inseparable_groups is not a list of lists of names")
    members = [name for group in groups for name in group]
    abstained = {name for name, channel in channels.items() if channel["status"] == NOT_SEPARABLE}
    if (
        any(len(group) < 2 for group in groups)
        or len(members) != len(set(members))
        or set(members) != abstained
    ):
        raise ContractError("inseparable_groups does not match the channel statuses")


def _median(values: list[float]) -> dict:
    ordered = sorted(values)
    if not ordered:
        return _rate(0, 0)
    low, high = ordered[(len(ordered) - 1) // 2], ordered[len(ordered) // 2]
    return {"value": low + (high - low) / 2, "n": len(ordered)}


def _mean(values: list[float]) -> dict:
    return _rate(math.fsum(values), len(values))


def _rate(total: float, n: int) -> dict:
    return {"value": total / n if n else None, "n": n}


def _cell(key: str, kind: str, result: dict) -> str:
    value, n = result["value"], result["n"]
    if value is None:
        return "n/a"
    if kind == "rate":
        return f"{value:.3f} ({round(value * n)}/{n})"
    if key.startswith("interval_score"):
        return f"{value:.3f} (mean, n={n})"
    return f"{value:.3f} (n={n})"


def _text(name: str) -> str:
    return name.replace("|", "\\|").replace("\n", " ")


def _row(cells: list[str]) -> str:
    return "| " + " | ".join(cells) + " |"


def _section(title: str, records: list[dict]) -> list[str]:
    setups = sorted({run["setup"] for run in records})
    summaries = {setup: summarize([r for r in records if r["setup"] == setup]) for setup in setups}
    lines = [f"## {title}", ""]
    for heading, columns in TABLES:
        header = ["Setup", "Runs", "Invalid"] + [label for label, _, _ in columns]
        lines += [f"### {heading}", "", _row(header), _row(["---"] * len(header))]
        for setup, summary in summaries.items():
            cells = [_text(setup), str(summary["runs"]), str(summary["invalid"])]
            cells += [_cell(key, kind, summary[key]) for _, key, kind in columns]
            lines.append(_row(cells))
        lines.append("")
    return lines


def _report(records: list[dict]) -> str:
    lines = [
        "# Results",
        "",
        "Metrics use valid runs only. Interval score is a mean (lower is better); ROAS error is a median.",
        "",
    ]
    lines += _section("All tasks", records)
    lines += _uncertainty(records)
    for family in sorted({run["family"] for run in records}):
        lines += _section(f"Family: {family}", [r for r in records if r["family"] == family])
    lines += ["## Invalid runs", ""]
    invalid = [run for run in records if run["outcome"] == "invalid"]
    lines += [
        f"- {_text(run['setup'])}/{_text(run['repeat'])}/{run['task']}: {_text(run['reason'])}" for run in invalid
    ] or ["None."]
    return "\n".join(lines) + "\n"
