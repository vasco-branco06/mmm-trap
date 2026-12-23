import json

import pandas as pd

from mmm_trap import baselines, scorer
from mmm_trap.tasks import TASKS, export


def test_regression_recovers_a_linear_effect_and_reports_an_interval(tmp_path):
    data = pd.DataFrame(
        {
            "date": [f"2024-01-{day:02d}" for day in range(1, 13)],
            "tv": [1, 4, 2, 8, 5, 7, 3, 9, 6, 2, 8, 4],
            "radio": [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8],
        }
    )
    data["revenue"] = 100 + 3 * data["tv"] + 2 * data["radio"]
    answer = baselines.regression(data)
    assert answer["channels"]["tv"] == {"status": "estimated", "roas": 3.0, "lo90": 3.0, "hi90": 3.0}
    assert answer["channels"]["radio"]["roas"] == 2.0
    assert set(answer["channels"]) == {"tv", "radio"}


def test_every_baseline_answer_is_valid_for_every_task(tmp_path):
    export(tmp_path / "export")
    baselines.write(tmp_path / "export", tmp_path / "runs")
    scorer.score(tmp_path / "export", tmp_path / "runs", tmp_path / "out")
    runs = json.loads((tmp_path / "out" / "scores.json").read_text())["runs"]
    assert {run["setup"] for run in runs} == {"baseline-breakeven", "baseline-regression"}
    assert len(runs) == 2 * len(TASKS)
    assert all(run["outcome"] == "valid" for run in runs)
