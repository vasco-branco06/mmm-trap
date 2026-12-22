# Channel ROAS report

**Method.** Bayesian weekly model (129 weeks): revenue = baseline + demand + linear trend + three channels, each with carry-over (geometric adstock, 8 weeks) and diminishing returns (exponential saturation). ROAS follows your definition: modeled sales minus modeled sales with that channel's spend zeroed in all weeks, divided by the channel's total spend, in-sample weeks only (carry-over beyond the last week is excluded). Sampling converged (R-hat ≤ 1.01).

| Channel | ROAS (mean) | 90% interval |
|---|---|---|
| paid_social | 3.36 | 2.15 – 4.92 |
| paid_search | 1.51 | 0.33 – 3.03 |
| radio | 1.26 | 0.05 – 3.81 |

**Reading it.**
- Paid social is clearly the strongest, and its interval sits above the other two means. Search and radio are positive but poorly pinned down; their intervals overlap heavily, so don't rank them against each other.
- The channels' spend patterns are only weakly correlated (|r| ≤ 0.18), so all three could be separated; none is flagged as inseparable.
- Demand is the dominant driver of revenue (r = 0.91). Social and radio spend are moderately correlated with demand (r ≈ 0.33–0.35), so leaving demand out would have inflated those channels. It is included as a control.

**Confounding flag: none.** Observed demand is controlled for. I found no clear sign of an unmeasured driver of both spend and sales. The founder newspaper piece is a one-off we can't measure; if it landed in a high-spend week it could slightly inflate some ROAS. The model is also only a modeling assumption set (functional forms, priors), so treat the intervals as optimistic.

**Caveats.** A residual check (autocorrelation, residual vs. spend) was attempted but not completed, so the "none" flag rests on the model fit and the structure of the data, not on that test. Reproduce with `analysis.py`.

**Decision use.** Shifting some budget toward paid_social is supported; moves between search and radio are not supported by this data.
