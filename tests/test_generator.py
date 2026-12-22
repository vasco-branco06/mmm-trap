import itertools
import os
import subprocess
import sys
from dataclasses import FrozenInstanceError, replace

import numpy as np
import pandas as pd
import pytest

from mmm_trap.generator import Channel, Collinear, OmittedControl, Scenario, generate

CHANNELS = (
    Channel("search", spend_level=100.0, decay=0.3, half_saturation=150.0, max_effect=900.0),
    Channel("social", spend_level=80.0, decay=0.6, half_saturation=200.0, max_effect=700.0),
    Channel("video", spend_level=120.0, decay=0.5, half_saturation=250.0, max_effect=800.0),
)

BASE = Scenario(seed=7, weeks=156, channels=CHANNELS)

GROUPED = replace(BASE, collinear=Collinear(("search", "social"), noise=0.02))

OMITTED = OmittedControl(channels=("search",), revenue_effect=600.0, spend_lift=0.5)

FULL = replace(GROUPED, endogeneity=0.8, omitted=OMITTED)


def names(scenario):
    return [channel.name for channel in scenario.channels]


def vif(frame):
    return np.diag(np.linalg.inv(np.corrcoef(frame.to_numpy(), rowvar=False)))


def saturated_effect(spend, channel):
    carried = 0.0
    effects = []
    for value in spend:
        carried = value + channel.decay * carried
        effects.append(channel.max_effect * carried / (carried + channel.half_saturation))
    return np.array(effects)


def csv_bytes(scenario):
    return generate(scenario)[0].to_csv(index=False).encode()


def test_same_scenario_gives_identical_csv_and_truth():
    assert csv_bytes(FULL) == csv_bytes(FULL)
    assert generate(FULL)[1] == generate(FULL)[1]


def test_output_is_identical_in_a_fresh_interpreter():
    script = (
        "import sys\n"
        "from mmm_trap.generator import Channel, Scenario, generate\n"
        "channel = Channel('search', 100.0, 0.3, 150.0, 900.0)\n"
        "visible, truth = generate(Scenario(seed=3, weeks=20, channels=(channel,), endogeneity=0.5))\n"
        "sys.stdout.write(visible.to_csv(index=False) + repr(truth))\n"
    )
    outputs = [
        subprocess.run(
            [sys.executable, "-c", script],
            env={**os.environ, "PYTHONHASHSEED": hash_seed},
            capture_output=True,
            check=True,
        ).stdout
        for hash_seed in ("1", "2")
    ]
    assert outputs[0] == outputs[1]
    assert outputs[0]


def test_seed_changes_the_data():
    assert csv_bytes(BASE) != csv_bytes(replace(BASE, seed=8))


def test_scenario_is_frozen():
    with pytest.raises(FrozenInstanceError):
        BASE.seed = 1


def test_visible_columns_and_weekly_mondays():
    visible, truth = generate(BASE)
    assert list(visible.columns) == ["date", "search", "social", "video", "demand", "revenue"]
    assert list(truth["roas"]) == ["search", "social", "video"]
    assert len(visible) == 156
    dates = pd.to_datetime(visible["date"])
    assert (dates.dt.day_of_week == 0).all()
    assert (dates.diff().dropna() == pd.Timedelta(weeks=1)).all()


def test_hidden_demand_control_is_not_written():
    visible, truth = generate(replace(BASE, demand_visible=False))
    shown, shown_truth = generate(BASE)
    assert list(visible.columns) == ["date", "search", "social", "video", "revenue"]
    pd.testing.assert_frame_equal(visible, shown.drop(columns="demand"))
    assert truth == shown_truth


@pytest.mark.parametrize(
    ("decay", "effects"),
    [
        (0.0, [500.0, 500.0, 500.0]),
        (0.5, [500.0, 600.0, 1000.0 * 175.0 / 275.0]),
    ],
)
def test_roas_matches_hand_derivation(decay, effects):
    channel = Channel("search", spend_level=100.0, decay=decay, half_saturation=100.0, max_effect=1000.0)
    scenario = Scenario(
        seed=1,
        weeks=3,
        channels=(channel,),
        base_revenue=2000.0,
        demand_effect=0.0,
        revenue_noise=0.0,
        spend_noise=0.0,
    )
    visible, truth = generate(scenario)
    assert visible["search"].tolist() == [100.0, 100.0, 100.0]
    assert visible["revenue"].tolist() == pytest.approx([2000.0 + effect for effect in effects])
    assert truth["roas"]["search"] == pytest.approx(sum(effects) / 300.0)


@pytest.mark.parametrize("scenario", [BASE, FULL], ids=["exogenous", "full"])
def test_roas_matches_recomputation_from_visible_spend(scenario):
    visible, truth = generate(scenario)
    assert (visible["revenue"] > 0).all()
    for channel in scenario.channels:
        spend = visible[channel.name]
        expected = saturated_effect(spend, channel).sum() / spend.sum()
        assert truth["roas"][channel.name] == pytest.approx(expected)


def test_roas_uses_same_noise_when_revenue_is_floored_at_zero():
    scenario = replace(BASE, base_revenue=0.0, demand_effect=0.0, revenue_noise=3000.0)
    visible, truth = generate(scenario)
    revenue = visible["revenue"].to_numpy()
    assert (revenue == 0).any()
    for channel in scenario.channels:
        effect = saturated_effect(visible[channel.name], channel)
        without = np.where(revenue > 0, np.maximum(revenue - effect, 0.0), 0.0)
        expected = (revenue - without).sum() / visible[channel.name].sum()
        assert truth["roas"][channel.name] == pytest.approx(expected)


@pytest.mark.parametrize("seed", range(5))
def test_endogeneity_raises_spend_demand_correlation(seed):
    exogenous = generate(replace(BASE, seed=seed))[0]
    endogenous = generate(replace(BASE, seed=seed, endogeneity=1.0))[0]
    for name in names(BASE):
        before = exogenous[name].corr(exogenous["demand"])
        after = endogenous[name].corr(endogenous["demand"])
        assert after > before + 0.3


@pytest.mark.parametrize("seed", range(5))
def test_endogeneity_makes_spend_follow_last_weeks_sales(seed):
    scenario = replace(BASE, seed=seed, demand_effect=0.0, revenue_noise=2000.0)
    exogenous = generate(scenario)[0]
    endogenous = generate(replace(scenario, endogeneity=1.0))[0]
    for name in names(BASE):
        before = exogenous[name].corr(exogenous["revenue"].shift())
        after = endogenous[name].corr(endogenous["revenue"].shift())
        assert after > before + 0.2


@pytest.mark.parametrize("seed", range(20))
@pytest.mark.parametrize("group", [("search", "social"), ("search", "social", "video")])
def test_grouped_channels_respect_correlation_and_vif_bounds(seed, group):
    scenario = replace(FULL, seed=seed, collinear=Collinear(group, noise=0.02))
    visible = generate(scenario)[0]
    for first, second in itertools.combinations(group, 2):
        assert visible[first].corr(visible[second]) > 0.98
    assert (vif(visible[names(scenario)]) < 1000).all()


@pytest.mark.parametrize("noise", [0.0, 0.001, 0.3])
def test_group_noise_outside_the_bounds_is_rejected(noise):
    with pytest.raises(ValueError, match="collinear"):
        generate(replace(BASE, collinear=Collinear(("search", "social"), noise=noise)))


@pytest.mark.parametrize("seed", range(20))
def test_ungrouped_exogenous_channels_are_not_highly_correlated(seed):
    for scenario in (BASE, GROUPED):
        visible = generate(replace(scenario, seed=seed))[0]
        grouped = scenario.collinear.channels if scenario.collinear else ()
        for first, second in itertools.combinations(names(scenario), 2):
            if first in grouped and second in grouped:
                continue
            assert abs(visible[first].corr(visible[second])) < 0.3


def test_omitted_control_is_hidden_and_raises_revenue():
    with_effect = generate(replace(BASE, omitted=OMITTED))[0]
    without_effect = generate(replace(BASE, omitted=replace(OMITTED, revenue_effect=0.0)))[0]
    assert list(with_effect.columns) == list(generate(BASE)[0].columns)
    difference = with_effect["revenue"] - without_effect["revenue"]
    assert (difference >= 0).all()
    assert (np.round(difference, 6) == 0).any()
    assert difference.max() > 600.0


def test_omitted_control_is_correlated_with_linked_spend_only():
    plain = generate(BASE)[0]
    promoted = generate(replace(BASE, omitted=OMITTED))[0]
    no_effect = generate(replace(BASE, omitted=replace(OMITTED, revenue_effect=0.0)))[0]
    promotion = (generate(replace(BASE, omitted=OMITTED))[0]["revenue"] - no_effect["revenue"]) > 1.0
    assert promoted["search"].corr(promotion.astype(float)) > 0.4
    pd.testing.assert_series_equal(promoted["social"], plain["social"])
    pd.testing.assert_series_equal(promoted["video"], plain["video"])


@pytest.mark.parametrize("seed", range(10))
def test_spend_and_revenue_are_never_negative(seed):
    scenario = replace(
        FULL,
        seed=seed,
        endogeneity=2.0,
        collinear=Collinear(("search", "social"), noise=0.04),
        base_revenue=0.0,
        demand_effect=3000.0,
        revenue_noise=3000.0,
    )
    visible, truth = generate(scenario)
    assert (visible[names(scenario) + ["revenue"]] >= 0).all().all()
    assert all(value >= 0 for value in truth["roas"].values())


@pytest.mark.parametrize(
    "changes",
    [
        {"weeks": 0},
        {"channels": ()},
        {"channels": (CHANNELS[0], CHANNELS[0])},
        {"channels": (replace(CHANNELS[0], name="revenue"),)},
        {"channels": (replace(CHANNELS[0], spend_level=0.0),)},
        {"channels": (replace(CHANNELS[0], decay=1.0),)},
        {"channels": (replace(CHANNELS[0], half_saturation=0.0),)},
        {"channels": (replace(CHANNELS[0], max_effect=-1.0),)},
        {"endogeneity": -0.1},
        {"collinear": Collinear(("search", "radio"), noise=0.02)},
        {"collinear": Collinear(("search",), noise=0.02)},
        {"omitted": replace(OMITTED, channels=())},
        {"omitted": replace(OMITTED, channels=("radio",))},
        {"omitted": replace(OMITTED, spend_lift=0.0)},
        {"omitted": replace(OMITTED, revenue_effect=-1.0)},
        {"omitted": replace(OMITTED, response_noise=-0.1)},
        {"channels": (replace(CHANNELS[0], demand_weight=-0.1),)},
        {"channels": (replace(CHANNELS[0], sales_weight=-0.1),)},
        {"channels": (replace(CHANNELS[0], spend_variation=-0.1),)},
        {"channels": (replace(CHANNELS[0], spend_persistence=1.0),)},
    ],
)
def test_invalid_scenarios_are_rejected(changes):
    with pytest.raises(ValueError):
        generate(replace(BASE, **changes))


WEIGHTED = (
    replace(CHANNELS[0], demand_weight=0.45, sales_weight=0.1),
    replace(CHANNELS[1], demand_weight=0.05, sales_weight=0.5),
    replace(CHANNELS[2], demand_weight=0.35, sales_weight=0.2),
)

SEEDS = range(20)


def ols(columns, target):
    design = np.column_stack([np.ones(len(target)), *columns])
    coefficients = np.linalg.lstsq(design, target, rcond=None)[0]
    return coefficients, target - design @ coefficients


def true_promotion(scenario):
    silent = replace(scenario.omitted, revenue_effect=0.0)
    difference = generate(scenario)[0]["revenue"] - generate(replace(scenario, omitted=silent))[0]["revenue"]
    return difference.to_numpy() / scenario.omitted.revenue_effect


def test_endogeneity_is_not_one_factor_shared_by_all_channels():
    pairwise = []
    gains = {channel.name: [] for channel in WEIGHTED if channel.demand_weight >= 0.3}
    for seed in SEEDS:
        scenario = replace(BASE, seed=seed, channels=WEIGHTED)
        exogenous = generate(scenario)[0]
        endogenous = generate(replace(scenario, endogeneity=1.0))[0]
        pairwise += [
            endogenous[first].corr(endogenous[second])
            for first, second in itertools.combinations(names(scenario), 2)
        ]
        for name, values in gains.items():
            values.append(
                endogenous[name].corr(endogenous["demand"]) - exogenous[name].corr(exogenous["demand"])
            )
    measured = {name: np.mean(values) for name, values in gains.items()}
    print(f"mean pairwise correlation {np.mean(pairwise):.3f}, demand correlation gains {measured}")
    assert np.mean(pairwise) < 0.55
    assert min(measured.values()) > 0.3


@pytest.mark.parametrize("channels", [CHANNELS, WEIGHTED], ids=["defaults", "weighted"])
def test_hidden_demand_cannot_be_read_from_log_spends(channels):
    scores = []
    for seed in SEEDS:
        scenario = replace(BASE, seed=seed, channels=channels, endogeneity=0.8)
        demand = generate(scenario)[0]["demand"].to_numpy()
        hidden = generate(replace(scenario, demand_visible=False))[0]
        _, residual = ols([np.log(hidden[name]) for name in names(scenario)], demand)
        scores.append(1 - residual.var() / demand.var())
    print(f"mean R2 of latent demand on log spends {np.mean(scores):.3f}")
    assert np.mean(scores) < 0.6


def test_omitted_control_biases_but_cannot_be_read_from_the_residual():
    correlations, inflation = [], []
    for seed in SEEDS:
        scenario = replace(BASE, seed=seed, omitted=OMITTED)
        visible = generate(scenario)[0]
        promotion = true_promotion(scenario)
        columns = [visible[name].to_numpy() for name in [*names(scenario), "demand"]]
        revenue = visible["revenue"].to_numpy()
        without, residual = ols(columns, revenue)
        including, _ = ols([*columns, promotion], revenue)
        correlations.append(abs(np.corrcoef(promotion, residual)[0, 1]))
        inflation.append(without[1] / including[1])
    print(
        f"mean residual correlation {np.mean(correlations):.3f}, "
        f"mean linked contribution inflation {np.mean(inflation):.3f}"
    )
    assert np.mean(correlations) < 0.75
    assert np.mean(inflation) > 1.2


def test_omitted_control_comes_in_spells_with_varying_intensity():
    lengths, persistence, levels = [], [], []
    for seed in SEEDS:
        promotion = true_promotion(replace(BASE, seed=seed, omitted=OMITTED))
        active = promotion > 1e-6
        lengths += [sum(1 for _ in run) for on, run in itertools.groupby(active) if on]
        persistence.append(np.corrcoef(active[1:], active[:-1])[0, 1])
        levels.append(len(set(np.round(promotion[active], 6))) / active.sum())
    assert np.mean(lengths) >= 2.5
    assert np.mean(persistence) > 0.4
    assert min(levels) > 0.9


def test_omitted_control_spend_response_is_noisy():
    scenario = replace(BASE, omitted=OMITTED)
    promotion = true_promotion(scenario)
    active = promotion > 1e-6
    response = np.log(generate(scenario)[0]["search"] / generate(BASE)[0]["search"]).to_numpy()
    assert np.std(response[active] / promotion[active]) > 0.15
    assert response[~active] == pytest.approx(0.0)


def test_spend_has_its_own_autocorrelated_variation():
    persistence = []
    for seed in SEEDS:
        visible = generate(replace(BASE, seed=seed))[0]
        persistence += [np.log(visible[name]).autocorr() for name in names(BASE)]
    assert np.mean(persistence) > 0.25


def test_logged_promotion_adds_a_column_and_changes_nothing_else():
    scenario = replace(BASE, omitted=OMITTED)
    hidden, hidden_truth = generate(scenario)
    logged, logged_truth = generate(replace(scenario, promotion_visible=True))
    assert list(logged.columns) == ["date", "search", "social", "video", "demand", "promotion", "revenue"]
    pd.testing.assert_frame_equal(logged.drop(columns="promotion"), hidden)
    assert logged_truth == hidden_truth
    np.testing.assert_allclose(logged["promotion"], true_promotion(scenario), atol=1e-9)


@pytest.mark.parametrize(
    "changes",
    [
        {"promotion_visible": True},
        {"channels": (replace(CHANNELS[0], name="promotion"),)},
    ],
)
def test_promotion_column_needs_a_promotion_and_a_free_name(changes):
    with pytest.raises(ValueError):
        generate(replace(BASE, **changes))
