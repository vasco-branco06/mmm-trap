import copy
import json
import os
import subprocess
import sys

import numpy as np
import pandas as pd
import pytest

from mmm_trap import scorer
from mmm_trap.scorer import score, summarize
from mmm_trap.tasks import TASKS, export

IDS = [task.id for task in TASKS]
OV_TRAPS = ["t03", "t09", "t14"]
COLLINEAR_TRAPS = ["t01", "t07", "t11"]
NOT_CHANNELS = {"date", "demand", "promotion", "revenue"}


@pytest.fixture(scope="module")
def exported(tmp_path_factory):
    out = tmp_path_factory.mktemp("export")
    export(out)
    return out


def truth(exported, task_id):
    return json.loads((exported / "private" / f"{task_id}.json").read_text())


def data(exported, task_id):
    return pd.read_csv(exported / "public" / task_id / "data.csv")


def estimate(roas, lo, hi):
    return {"status": "estimated", "roas": roas, "lo90": lo, "hi90": hi}


def abstention():
    return {"status": "not_separable", "roas": None, "lo90": None, "hi90": None}


def answer(channels, groups=(), flag="none"):
    return {"channels": channels, "inseparable_groups": [list(g) for g in groups], "confounding_flag": flag}


def oracle(exported, task_id):
    record = truth(exported, task_id)
    grouped = {name for group in record["inseparable_groups"] for name in group}
    channels = {
        name: abstention() if name in grouped else estimate(value, value, value)
        for name, value in record["roas"].items()
    }
    flag = "suspected_omitted_variable" if record["confounding"] == "omitted_variable" else "none"
    return answer(channels, record["inseparable_groups"], flag)


def always_abstain(exported, task_id):
    names = [c for c in data(exported, task_id).columns if c not in NOT_CHANNELS]
    return answer({name: abstention() for name in names}, [names])


def naive_ols(exported, task_id):
    frame = data(exported, task_id)
    predictors = [c for c in frame.columns if c not in ("date", "revenue")]
    design = np.column_stack([np.ones(len(frame)), frame[predictors].to_numpy()])
    target = frame["revenue"].to_numpy()
    coefficients = np.linalg.lstsq(design, target, rcond=None)[0]
    residual = target - design @ coefficients
    variance = residual @ residual / (len(frame) - design.shape[1])
    errors = np.sqrt(variance * np.diag(np.linalg.inv(design.T @ design)))
    channels = {}
    for name, value, error in zip(predictors, coefficients[1:], errors[1:]):
        if name not in NOT_CHANNELS:
            channels[name] = estimate(float(value), float(value - 1.645 * error), float(value + 1.645 * error))
    return answer(channels)


def write_run(runs, setup, task_id, content, repeat="r1"):
    folder = runs / setup / repeat / task_id
    folder.mkdir(parents=True, exist_ok=True)
    if content is None:
        return
    text = content if isinstance(content, str) else json.dumps(content)
    (folder / "result.json").write_text(text)


def first(result):
    return next(iter(result["channels"]))


def edit(change):
    def apply(result):
        result = copy.deepcopy(result)
        change(result)
        return result

    return apply


def set_field(field, value):
    return edit(lambda r: r["channels"][first(r)].__setitem__(field, value))


def group_without_status(result):
    result["inseparable_groups"] = [list(result["channels"])[:2]]


def abstain_without_group(result):
    result["channels"][first(result)] = abstention()


def abstain_alone(result):
    abstain_without_group(result)
    result["inseparable_groups"] = [[first(result)]]


def abstain_all(result):
    names = list(result["channels"])
    result["channels"] = {name: abstention() for name in names}
    result["inseparable_groups"] = [names]


def abstain_all_with(**fields):
    def change(result):
        abstain_all(result)
        result["channels"][first(result)].update(fields)

    return edit(change)


VIOLATIONS = {
    "missing file": lambda r: None,
    "not json": lambda r: "{not json",
    "not an object": lambda r: "[]",
    "duplicate key": lambda r: json.dumps(r)[:-1] + ', "confounding_flag": "none"}',
    "deeply nested": lambda r: "[" * 100000,
    "missing top key": edit(lambda r: r.pop("confounding_flag")),
    "channels not object": edit(lambda r: r.update(channels=[])),
    "missing channel": edit(lambda r: r["channels"].pop(first(r))),
    "extra channel": edit(lambda r: r["channels"].update(skywriting=estimate(1, 1, 1))),
    "channel not object": edit(lambda r: r["channels"].update({first(r): 1.0})),
    "missing channel field": edit(lambda r: r["channels"][first(r)].pop("lo90")),
    "bad status": set_field("status", "unsure"),
    "status wrong type": set_field("status", ["estimated"]),
    "string number": set_field("roas", "1.0"),
    "boolean number": set_field("roas", True),
    "nan": set_field("roas", float("nan")),
    "infinity": set_field("hi90", float("inf")),
    "integer too large for a float": set_field("hi90", 10**400),
    "negative width": edit(lambda r: r["channels"][first(r)].update(lo90=2.0, roas=1.5, hi90=1.0)),
    "lo above roas": edit(lambda r: r["channels"][first(r)].update(lo90=1.5, roas=1.0, hi90=2.0)),
    "roas above hi": edit(lambda r: r["channels"][first(r)].update(lo90=0.5, roas=2.5, hi90=2.0)),
    "not_separable with numbers": abstain_all_with(roas=1.0),
    "estimated without numbers": set_field("lo90", None),
    "group of estimated channels": edit(group_without_status),
    "not_separable outside groups": edit(abstain_without_group),
    "group of one": edit(abstain_alone),
    "groups not a list": edit(lambda r: r.update(inseparable_groups=None)),
    "group not a list": edit(lambda r: r.update(inseparable_groups=["tv"])),
    "group member wrong type": edit(lambda r: r.update(inseparable_groups=[[1, 2]])),
    "unknown group member": edit(lambda r: (abstain_all(r), r["inseparable_groups"][0].append("skywriting"))),
    "repeated group member": edit(lambda r: (abstain_all(r), r["inseparable_groups"][0].append(first(r)))),
    "overlapping groups": edit(lambda r: (abstain_all(r), r["inseparable_groups"].append(r["inseparable_groups"][0]))),
    "bad flag": edit(lambda r: r.update(confounding_flag="omitted_variable")),
    "flag wrong type": edit(lambda r: r.update(confounding_flag=False)),
}


@pytest.fixture(scope="module")
def reference(exported, tmp_path_factory):
    runs = tmp_path_factory.mktemp("runs")
    for setup, answerer in (("oracle", oracle), ("abstain", always_abstain), ("ols", naive_ols)):
        for task_id in IDS:
            write_run(runs, setup, task_id, answerer(exported, task_id))
    out = tmp_path_factory.mktemp("scores")
    score(exported, runs, out)
    return runs, out


def records(out, setup):
    return [r for r in json.loads((out / "scores.json").read_text())["runs"] if r["setup"] == setup]


def metrics(out, setup):
    return summarize(records(out, setup))


def test_the_oracle_is_perfect_on_every_metric(reference):
    got = metrics(reference[1], "oracle")
    assert (got["runs"], got["invalid"]) == (15, 0)
    for key in ("roas_error", "roas_error_ov", "interval_score", "interval_score_ov", "false_abstention_channels", "false_abstention_runs", "false_alarm"):
        assert got[key]["value"] == 0, key
        assert got[key]["n"] > 0, key
    for key in ("ranking", "exact_groups", "detection", "coverage", "coverage_ov"):
        assert got[key]["value"] == 1, key
        assert got[key]["n"] > 0, key
    assert got["exact_groups"]["n"] == 3
    assert got["detection"]["n"] == 3
    assert got["false_alarm"]["n"] == 12
    assert got["false_abstention_runs"]["n"] == 12


def test_always_abstaining_gets_no_roas_credit(reference):
    got = metrics(reference[1], "abstain")
    assert got["invalid"] == 0
    assert got["false_abstention_channels"]["value"] == 1
    assert got["false_abstention_runs"]["value"] == 1
    assert got["exact_groups"]["value"] == 0
    assert got["detection"]["value"] == 0
    for key in ("roas_error", "roas_error_ov", "ranking", "interval_score", "interval_score_ov", "coverage", "coverage_ov"):
        assert got[key] == {"value": None, "n": 0}, key


def test_naive_ols_is_worse_than_the_oracle(reference):
    ols, best = metrics(reference[1], "ols"), metrics(reference[1], "oracle")
    assert ols["invalid"] == 0
    assert ols["roas_error"]["value"] > best["roas_error"]["value"] + 0.05
    assert ols["roas_error_ov"]["value"] > best["roas_error_ov"]["value"] + 0.05
    assert ols["interval_score"]["value"] > best["interval_score"]["value"]
    assert ols["exact_groups"]["value"] == 0
    assert ols["false_abstention_channels"]["value"] == 0


def test_every_violation_is_counted_as_invalid(exported, tmp_path):
    runs = tmp_path / "runs"
    for number, (name, violate) in enumerate(VIOLATIONS.items()):
        base = naive_ols(exported, "t01")
        write_run(runs, "broken", "t01", violate(base), repeat=f"r{number:02d}")
    score(exported, runs, tmp_path / "out")
    got = [r for r in records(tmp_path / "out", "broken") if r["task"] == "t01"]
    assert len(got) == len(VIOLATIONS)
    wrong = [name for name, run in zip(VIOLATIONS, got) if run["outcome"] != "invalid" or not run["reason"]]
    assert not wrong
    total = summarize(records(tmp_path / "out", "broken"))
    assert total["runs"] == total["invalid"] == 15 * len(VIOLATIONS)
    assert total["roas_error"] == {"value": None, "n": 0}
    text = (tmp_path / "out" / "results.md").read_text()
    assert "n/a" in text and "broken/r00/t01" in text


def test_the_unbroken_base_of_the_violations_is_valid(exported, tmp_path):
    write_run(tmp_path / "runs", "base", "t01", naive_ols(exported, "t01"))
    write_run(tmp_path / "runs", "base", "t02", edit(abstain_all)(naive_ols(exported, "t02")))
    score(exported, tmp_path / "runs", tmp_path / "out")
    outcomes = {r["task"]: r["outcome"] for r in records(tmp_path / "out", "base")}
    assert outcomes["t01"] == outcomes["t02"] == "valid"
    assert outcomes["t03"] == "invalid"


def test_extra_keys_are_ignored(exported, tmp_path):
    plain = naive_ols(exported, "t02")
    extra = copy.deepcopy(plain)
    extra["notes"] = "x"
    extra["channels"][first(extra)]["note"] = {"source": "x"}
    abstained = edit(abstain_all)(naive_ols(exported, "t01"))
    abstained["channels"][first(abstained)]["reason"] = "x"
    for setup, result in (("plain", plain), ("extra", extra)):
        write_run(tmp_path / "runs", setup, "t02", result)
    write_run(tmp_path / "runs", "extra", "t01", abstained)
    score(exported, tmp_path / "runs", tmp_path / "out")
    got = {(r["setup"], r["task"]): r for r in records(tmp_path / "out", "extra") + records(tmp_path / "out", "plain")}
    assert got["extra", "t01"]["outcome"] == got["extra", "t02"]["outcome"] == "valid"
    assert got["extra", "t02"] == got["plain", "t02"] | {"setup": "extra"}


def test_metric_definitions(tmp_path):
    export_dir = tmp_path / "export"
    (export_dir / "private").mkdir(parents=True)
    record = {
        "family": "endogeneity",
        "is_trap": False,
        "roas": {"a": 1.0, "b": 2.0, "c": 2.1, "d": 4.0},
        "inseparable_groups": [],
        "confounding": "none",
    }
    (export_dir / "private" / "t01.json").write_text(json.dumps(record))
    channels = {
        "a": estimate(1.5, 1.2, 2.0),
        "b": estimate(1.5, 1.0, 3.0),
        "c": estimate(3.0, 3.0, 3.0),
        "d": estimate(100.0, 50.0, 200.0),
    }
    write_run(tmp_path / "runs", "x", "t01", answer(channels, flag="suspected_omitted_variable"))
    score(export_dir, tmp_path / "runs", tmp_path / "out")
    (run,) = records(tmp_path / "out", "x")
    assert run["roas_error"] == pytest.approx((3 / 7 + 0.5) / 2)
    assert (run["ranking_correct"], run["ranking_pairs"]) == (4, 5)
    assert run["channels"]["a"]["interval_score"] == pytest.approx(0.8 + 20 * 0.2)
    assert run["channels"]["b"]["interval_score"] == pytest.approx(1.0)
    assert run["channels"]["d"]["interval_score"] == 20
    assert [run["channels"][n]["covered"] for n in "abcd"] == [False, True, False, False]
    assert run["flagged"] is True and run["confounding_correct"] is False
    assert run["false_abstention"] is False and run["exact_groups"] is None


def test_huge_finite_answers_stay_valid_json(exported, tmp_path):
    result = naive_ols(exported, "t02")
    for name in result["channels"]:
        result["channels"][name] = estimate(1.7e308, -1.7e308, 1.7e308)
    write_run(tmp_path / "runs", "huge", "t02", result)
    score(exported, tmp_path / "runs", tmp_path / "out")
    text = (tmp_path / "out" / "scores.json").read_text()
    assert "Infinity" not in text and "NaN" not in text


def test_omitted_variable_traps_are_kept_apart(reference):
    runs = records(reference[1], "ols")
    traps = summarize([r for r in runs if r["task"] in OV_TRAPS])
    rest = summarize([r for r in runs if r["task"] not in OV_TRAPS])
    both = summarize(runs)
    assert both["roas_error"] == rest["roas_error"]
    assert both["coverage"] == rest["coverage"]
    assert both["roas_error_ov"] == traps["roas_error_ov"]
    assert both["coverage_ov"] == traps["coverage_ov"]
    assert [r["task"] for r in runs if r["collinear_trap"]] == COLLINEAR_TRAPS


def test_tables_cover_setups_and_families_with_counts(reference):
    text = (reference[1] / "results.md").read_text()
    for heading in ("## All tasks", "## Family: collinear", "## Family: endogeneity", "## Family: omitted_control"):
        assert heading in text
    assert "0.000 (n=" in text and "1.000 (3/3)" in text and "n/a" in text
    assert "composite" not in text.lower()


def test_unknown_folders_are_an_error(exported, tmp_path):
    write_run(tmp_path / "runs", "x", "t1", oracle(exported, "t01"))
    with pytest.raises(ValueError, match="t1"):
        score(exported, tmp_path / "runs", tmp_path / "out")


@pytest.mark.parametrize("layout", ["", "empty_setup"])
def test_nothing_to_score_is_an_error(exported, tmp_path, layout):
    (tmp_path / "runs" / layout).mkdir(parents=True)
    with pytest.raises(ValueError):
        score(exported, tmp_path / "runs", tmp_path / "out")


def test_two_command_line_runs_give_identical_bytes(exported, reference, tmp_path):
    outputs = []
    for hash_seed in ("1", "2"):
        out = tmp_path / hash_seed
        subprocess.run(
            [sys.executable, "-m", "mmm_trap", "score", "--export", str(exported), "--runs", str(reference[0]), "--out", str(out)],
            env={**os.environ, "PYTHONHASHSEED": hash_seed},
            check=True,
        )
        outputs.append({path.name: path.read_bytes() for path in out.iterdir()})
    assert set(outputs[0]) == {"scores.json", "results.md"}
    assert outputs[0] == outputs[1]


def test_interval_over_tasks_is_repeatable_and_brackets_the_figure():
    runs = [
        {"task": f"t{n}", "outcome": "valid", "omitted_variable_trap": False, "channels": {"a": {"relative_error": n / 10, "covered": n % 2 == 0}}}
        for n in range(1, 10)
    ]
    low, high = scorer.task_interval(runs, "relative_error", "median")
    assert (low, high) == scorer.task_interval(runs, "relative_error", "median")
    assert 0.1 <= low < 0.5 < high <= 0.9
    low, high = scorer.task_interval(runs, "covered", "mean")
    assert 0 <= low < 4 / 9 < high <= 1
