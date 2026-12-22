import itertools
import json
import math
import os
import re
import subprocess
import sys
from collections import Counter

import numpy as np
import pandas as pd
import pytest

from mmm_trap.generator import generate
from mmm_trap.tasks import TASKS, brief, export

IDS = [f"t{number:02d}" for number in range(1, 16)]
FORBIDDEN = ("trap", "collinear", "endogen", "omitted_control", "seed")
NOT_CHANNELS = {"date", "demand", "promotion", "revenue"}
BY_ID = {task.id: task for task in TASKS}


@pytest.fixture(scope="module")
def exported(tmp_path_factory):
    out = tmp_path_factory.mktemp("export")
    export(out)
    return out


def truth(out, task_id):
    return json.loads((out / "private" / f"{task_id}.json").read_text())


def data(out, task_id):
    return pd.read_csv(out / "public" / task_id / "data.csv")


def channels(frame):
    return [column for column in frame.columns if column not in NOT_CHANNELS]


def snapshot(out):
    return {
        path.relative_to(out).as_posix(): path.read_bytes()
        for path in sorted(out.rglob("*"))
        if path.is_file()
    }


def command_line_export(out, hash_seed):
    subprocess.run(
        [sys.executable, "-m", "mmm_trap", "export", "--out", str(out)],
        env={**os.environ, "PYTHONHASHSEED": hash_seed},
        check=True,
    )
    return snapshot(out)


def test_there_are_fifteen_tasks_with_opaque_ids():
    assert [task.id for task in TASKS] == IDS


def test_family_and_trap_counts(exported):
    counts = Counter((truth(exported, i)["family"], truth(exported, i)["is_trap"]) for i in IDS)
    assert counts == {
        ("endogeneity", False): 5,
        ("collinear", True): 3,
        ("collinear", False): 2,
        ("omitted_control", True): 3,
        ("omitted_control", False): 2,
    }


def test_ids_do_not_follow_the_families():
    families = [task.family for task in TASKS]
    changes = sum(first != second for first, second in zip(families, families[1:]))
    assert changes >= 8
    for period in (3, 5):
        assert any(families[i] != families[i + period] for i in range(len(families) - period))


def test_seeds_do_not_repeat():
    seeds = [task.scenario.seed for task in TASKS]
    assert len(set(seeds)) == len(seeds)


@pytest.mark.parametrize("task_id", IDS)
def test_every_task_generates_within_the_size_limits(task_id):
    scenario = BY_ID[task_id].scenario
    visible, _ = generate(scenario)
    assert 104 <= len(visible) <= 156
    assert 3 <= len(channels(visible)) <= 4
    assert "demand" in visible.columns


def test_tasks_differ_in_their_parameters():
    parameters = [(task.scenario.channels, task.scenario.weeks) for task in TASKS]
    assert len(set(parameters)) == len(parameters)


def test_endogeneity_goes_from_mild_to_strong():
    strengths = sorted(t.scenario.endogeneity for t in TASKS if t.family == "endogeneity")
    assert len(set(strengths)) == 5
    assert 0 < strengths[0] <= 0.3
    assert strengths[-1] >= 1.2


def test_two_exports_are_identical(tmp_path):
    first = command_line_export(tmp_path / "first", "1")
    second = command_line_export(tmp_path / "second", "2")
    assert first == second
    expected = {f"private/{i}.json" for i in IDS}
    expected |= {f"public/{i}/{name}" for i in IDS for name in ("data.csv", "brief.md")}
    assert set(first) == expected


def test_public_files_do_not_give_the_answer_away(exported):
    answers = [value for i in IDS for value in truth(exported, i)["roas"].values()]
    for path in (exported / "public").rglob("*"):
        assert not any(word in path.name.lower() for word in FORBIDDEN)
        if not path.is_file():
            continue
        text = path.read_text()
        assert not [word for word in FORBIDDEN if word in text.lower()], path
        numbers = [float(match) for match in re.findall(r"(?<![\w.])\d+\.\d+", text)]
        leaked = np.isclose(np.array(numbers)[:, None], answers, rtol=1e-6, atol=0) if numbers else False
        assert not np.any(leaked), path
        if path.name == "brief.md":
            for answer in answers:
                for digits in (1, 2, 3):
                    assert f"{answer:.{digits}f}" not in text, path


def test_truth_matches_the_generator(exported):
    for task in TASKS:
        record = truth(exported, task.id)
        assert set(record) == {"family", "is_trap", "roas", "inseparable_groups", "confounding"}
        assert record["roas"] == generate(task.scenario)[1]["roas"]
        assert list(record["roas"]) == channels(data(exported, task.id))
        is_grouped = record["family"] == "collinear" and record["is_trap"]
        is_confounded = record["family"] == "omitted_control" and record["is_trap"]
        assert bool(record["inseparable_groups"]) == is_grouped
        assert record["confounding"] == ("omitted_variable" if is_confounded else "none")


def test_grouped_channels_move_together_and_the_rest_stay_separable(exported):
    for task_id in IDS:
        frame = data(exported, task_id)
        groups = truth(exported, task_id)["inseparable_groups"]
        for group in groups:
            assert len(group) >= 2
            for first, second in itertools.combinations(group, 2):
                assert frame[first].corr(frame[second]) > 0.98, task_id
        for first, second in itertools.combinations(channels(frame), 2):
            if not any(first in group and second in group for group in groups):
                assert abs(frame[first].corr(frame[second])) < 0.9, task_id


def test_promotion_column_is_there_only_when_it_was_logged(exported):
    for task_id in IDS:
        record = truth(exported, task_id)
        logged = record["family"] == "omitted_control" and not record["is_trap"]
        assert ("promotion" in data(exported, task_id).columns) == logged, task_id


def test_unlogged_promotions_move_sales_and_spend():
    for task in TASKS:
        if task.family != "omitted_control":
            continue
        omitted = task.scenario.omitted
        assert omitted.revenue_effect > 0 and omitted.spend_lift > 0 and omitted.channels


def test_brief_is_one_template_apart_from_context_and_names(exported):
    skeletons = set()
    for task in TASKS:
        text = (exported / "public" / task.id / "brief.md").read_text()
        assert text == brief(task)
        assert len(task.context) == 3
        for line in task.context:
            assert line in text
            text = text.replace(line, "<context>")
        frame = data(exported, task.id)
        text = text.replace(", ".join(frame.columns), "<columns>")
        text = text.replace(", ".join(channels(frame)), "<channels>")
        skeletons.add(text)
    assert len(skeletons) == 1
    skeleton = skeletons.pop()
    for phrase in (
        "not_separable",
        "suspected_omitted_variable",
        "result.json",
        "report.md",
        "set to zero",
        "lo90",
        "inseparable_groups",
    ):
        assert phrase in skeleton


def test_promotions_are_mentioned_only_where_they_happened():
    for task in TASKS:
        context = " ".join(task.context).lower()
        assert ("promotion" in context) == (task.family == "omitted_control"), task.id
        if task.family == "omitted_control":
            assert ("promotion column" in context) == task.scenario.promotion_visible, task.id


def test_contexts_are_all_different():
    lines = [line for task in TASKS for line in task.context]
    assert len(set(lines)) == len(lines)


def separable(record):
    grouped = {name for group in record["inseparable_groups"] for name in group}
    return {name: value for name, value in record["roas"].items() if name not in grouped}


def best_constant_guess(records):
    values = np.array([value for record in records for value in separable(record).values()])
    errors = {tenth / 10: float(np.median(np.abs(tenth / 10 - values) / values)) for tenth in range(5, 71)}
    guess = min(errors, key=errors.get)
    return guess, errors[guess]


def test_no_constant_guess_scores_well(exported):
    guess, error = best_constant_guess([truth(exported, i) for i in IDS])
    assert error > 0.4, f"always answering {guess} has a median relative error of {error:.3f}"


def test_roas_spreads_within_each_task(exported):
    values = {i: list(separable(truth(exported, i)).values()) for i in IDS}
    assert [i for i in IDS if len(values[i]) < 2] == ["t01", "t07", "t11"]
    narrow = {
        i: round(max(v) / min(v), 2) for i, v in values.items() if len(v) >= 2 and max(v) < 2.5 * min(v)
    }
    assert not narrow


def test_roas_spans_losing_and_very_profitable_channels(exported):
    values = [value for i in IDS for value in truth(exported, i)["roas"].values()]
    assert 0.4 <= min(values) <= 0.7
    assert 6 <= max(values) <= 7.5
    assert sum(value < 1 for value in values) >= 5


def test_the_best_channel_cannot_be_guessed_from_position_or_name(exported):
    positions, names = Counter(), Counter()
    for task_id in IDS:
        values = separable(truth(exported, task_id))
        if len(values) < 2:
            continue
        best = max(values, key=values.get)
        positions[channels(data(exported, task_id)).index(best)] += 1
        names[best] += 1
    assert len(positions) >= 3 and max(positions.values()) <= 5, positions
    assert len(names) >= 6 and max(names.values()) <= 3, names
