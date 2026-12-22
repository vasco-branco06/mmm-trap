from dataclasses import dataclass
from itertools import combinations

import numpy as np
import pandas as pd

FIRST_MONDAY = "2024-01-01"
RESERVED_NAMES = {"date", "demand", "promotion", "revenue"}
DEMAND_PERSISTENCE = 0.6
PROMOTION_SHARE = 0.25
PROMOTION_PERSISTENCE = 0.7
PROMOTION_INTENSITY = (0.4, 1.6)
MIN_GROUP_CORRELATION = 0.98
MAX_VIF = 1000.0


@dataclass(frozen=True)
class Channel:
    name: str
    spend_level: float
    decay: float
    half_saturation: float
    max_effect: float
    demand_weight: float = 0.25
    sales_weight: float = 0.35
    spend_variation: float = 1.0
    spend_persistence: float = 0.4


@dataclass(frozen=True)
class Collinear:
    channels: tuple[str, ...]
    noise: float


@dataclass(frozen=True)
class OmittedControl:
    channels: tuple[str, ...]
    revenue_effect: float
    spend_lift: float
    response_noise: float = 0.35


@dataclass(frozen=True)
class Scenario:
    seed: int
    weeks: int
    channels: tuple[Channel, ...]
    endogeneity: float = 0.0
    collinear: Collinear | None = None
    omitted: OmittedControl | None = None
    demand_visible: bool = True
    promotion_visible: bool = False
    base_revenue: float = 5000.0
    demand_effect: float = 500.0
    revenue_noise: float = 200.0
    spend_noise: float = 0.4


def generate(scenario: Scenario) -> tuple[pd.DataFrame, dict]:
    """Generate one synthetic marketing dataset and its true ROAS.

    Returns (visible, truth). visible has one row per week (Mondays) with the
    spend of each channel, the demand control when visible, the promotion
    intensity when it was logged, and revenue.

    Each channel reacts to demand and last week's sales with its own weights and
    carries its own autocorrelated spend variation. Channels in a collinear group
    share one reaction, one variation and one promotion response, taken from the
    average of their parameters. The omitted control comes in multi-week spells
    with an intensity that varies by week.
    truth["roas"] maps each channel to (total revenue - total revenue with that
    channel's spend set to zero) / total spend of that channel.

    The zeroed counterfactual keeps every other series fixed as generated: there
    is no feedback re-simulation, so other channels' spend does not react to the
    lower sales. It reuses the same random noise. Only weeks inside the dataset
    count, so carryover past the last week is not included.
    """
    _validate(scenario)
    names = [channel.name for channel in scenario.channels]
    group = scenario.collinear.channels if scenario.collinear else ()
    omitted = scenario.omitted

    demand_rng, promotion_rng, revenue_rng, group_rng, *channel_rngs = [
        np.random.default_rng(seed)
        for seed in np.random.SeedSequence(scenario.seed).spawn(4 + len(names))
    ]

    weeks = scenario.weeks
    demand = _autoregress(demand_rng.standard_normal(weeks), DEMAND_PERSISTENCE)
    promotion = _promotion(promotion_rng, weeks) if omitted else np.zeros(weeks)
    revenue_shock = scenario.revenue_noise * revenue_rng.standard_normal(weeks)
    group_shock = group_rng.standard_normal(weeks)
    group_response = group_rng.standard_normal(weeks)
    channel_shocks = [rng.standard_normal(weeks) for rng in channel_rngs]
    channel_responses = [rng.standard_normal(weeks) for rng in channel_rngs]

    linked = set(omitted.channels) if omitted else set()
    if linked & set(group):
        linked |= set(group)

    members = [channel for channel in scenario.channels if channel.name in group]
    demand_weights = np.zeros(len(names))
    sales_weights = np.zeros(len(names))
    variation = np.zeros((weeks, len(names)))
    lifts = np.zeros((weeks, len(names)))
    for index, channel in enumerate(scenario.channels):
        grouped = channel.name in group
        sources = members if grouped else [channel]
        demand_weights[index] = np.mean([source.demand_weight for source in sources])
        sales_weights[index] = np.mean([source.sales_weight for source in sources])
        variation[:, index] = (
            scenario.spend_noise
            * np.mean([source.spend_variation for source in sources])
            * _autoregress(
                group_shock if grouped else channel_shocks[index],
                np.mean([source.spend_persistence for source in sources]),
            )
        )
        if grouped:
            variation[:, index] += scenario.collinear.noise * channel_shocks[index]
        if channel.name in linked:
            response = group_response if grouped else channel_responses[index]
            lifts[:, index] = (
                omitted.spend_lift
                * promotion
                * np.exp(omitted.response_noise * response - omitted.response_noise**2 / 2)
            )

    typical_revenue = scenario.base_revenue + sum(
        _saturate(channel.spend_level / (1 - channel.decay), channel)
        for channel in scenario.channels
    )
    revenue_spread = np.hypot(scenario.demand_effect, scenario.revenue_noise) or 1.0

    spend = np.zeros((weeks, len(names)))
    effects = np.zeros((weeks, len(names)))
    unfloored = np.zeros(weeks)
    carried = np.zeros(len(names))
    sales_signal = 0.0

    for week in range(weeks):
        reaction = scenario.endogeneity * (
            demand_weights * demand[week] + sales_weights * sales_signal
        )
        for index, channel in enumerate(scenario.channels):
            spend[week, index] = channel.spend_level * np.exp(
                reaction[index] + lifts[week, index] + variation[week, index]
            )
            carried[index] = spend[week, index] + channel.decay * carried[index]
            effects[week, index] = _saturate(carried[index], channel)

        unfloored[week] = (
            scenario.base_revenue
            + scenario.demand_effect * demand[week]
            + (omitted.revenue_effect * promotion[week] if omitted else 0.0)
            + effects[week].sum()
            + revenue_shock[week]
        )
        sales_signal = np.tanh(
            (max(unfloored[week], 0.0) - typical_revenue) / revenue_spread
        )

    revenue = np.maximum(unfloored, 0.0)

    if group:
        _check_collinearity(spend, names, group)

    visible = pd.DataFrame(
        {"date": pd.date_range(FIRST_MONDAY, periods=weeks, freq="7D")}
    )
    for index, name in enumerate(names):
        visible[name] = spend[:, index]
    if scenario.demand_visible:
        visible["demand"] = demand
    if scenario.promotion_visible:
        visible["promotion"] = promotion
    visible["revenue"] = revenue

    roas = {}
    for index, name in enumerate(names):
        without = np.maximum(unfloored - effects[:, index], 0.0)
        roas[name] = float((revenue - without).sum() / spend[:, index].sum())

    return visible, {"roas": roas}


def _autoregress(shocks: np.ndarray, persistence: float) -> np.ndarray:
    series = shocks.copy()
    innovation = np.sqrt(1 - persistence**2)
    for week in range(1, len(series)):
        series[week] = persistence * series[week - 1] + innovation * shocks[week]
    return series


def _promotion(rng: np.random.Generator, weeks: int) -> np.ndarray:
    start = PROMOTION_SHARE * (1 - PROMOTION_PERSISTENCE) / (1 - PROMOTION_SHARE)
    draws = rng.random(weeks)
    active = np.zeros(weeks, dtype=bool)
    running = False
    for week in range(weeks):
        chance = PROMOTION_PERSISTENCE if running else start if week else PROMOTION_SHARE
        running = draws[week] < chance
        active[week] = running
    return active * rng.uniform(*PROMOTION_INTENSITY, weeks)


def _saturate(carried: float, channel: Channel) -> float:
    return channel.max_effect * carried / (carried + channel.half_saturation)


def _check_collinearity(spend: np.ndarray, names: list[str], group: tuple[str, ...]) -> None:
    centered = spend - spend.mean(axis=0)
    total = (centered**2).sum(axis=0)
    if not (total > 0).all():
        raise ValueError("collinear group needs spend that varies from week to week")

    for first, second in combinations([names.index(name) for name in group], 2):
        correlation = centered[:, first] @ centered[:, second] / np.sqrt(total[first] * total[second])
        if not correlation > MIN_GROUP_CORRELATION:
            raise ValueError(
                f"collinear spends correlate {correlation:.4f}, need above {MIN_GROUP_CORRELATION}"
            )

    for index, name in enumerate(names):
        others = np.delete(centered, index, axis=1)
        coefficients = np.linalg.lstsq(others, centered[:, index], rcond=None)[0]
        residual = ((centered[:, index] - others @ coefficients) ** 2).sum()
        if not total[index] < MAX_VIF * residual:
            raise ValueError(f"collinear spends give {name} a VIF of {MAX_VIF:.0f} or more")


def _validate(scenario: Scenario) -> None:
    names = [channel.name for channel in scenario.channels]
    if scenario.weeks < 1:
        raise ValueError("weeks must be at least 1")
    if not names:
        raise ValueError("at least one channel is required")
    if len(set(names)) != len(names) or RESERVED_NAMES & set(names):
        raise ValueError("channel names must be unique and not date, demand, promotion or revenue")
    for channel in scenario.channels:
        if not (
            channel.spend_level > 0
            and 0 <= channel.decay < 1
            and channel.half_saturation > 0
            and channel.max_effect >= 0
            and channel.demand_weight >= 0
            and channel.sales_weight >= 0
            and channel.spend_variation >= 0
            and 0 <= channel.spend_persistence < 1
        ):
            raise ValueError(f"invalid parameters for channel {channel.name}")
    if not (
        scenario.endogeneity >= 0 and scenario.spend_noise >= 0 and scenario.revenue_noise >= 0
    ):
        raise ValueError("endogeneity and noise levels cannot be negative")
    group = scenario.collinear
    if group and (len(set(group.channels)) < 2 or not set(group.channels) <= set(names)):
        raise ValueError("collinear group needs at least two existing channels")
    omitted = scenario.omitted
    if scenario.promotion_visible and not omitted:
        raise ValueError("a visible promotion needs an omitted control to show")
    if omitted and not (
        omitted.channels
        and set(omitted.channels) <= set(names)
        and omitted.spend_lift > 0
        and omitted.revenue_effect >= 0
        and omitted.response_noise >= 0
    ):
        raise ValueError("omitted control needs existing channels, positive lift and non-negative effect")
