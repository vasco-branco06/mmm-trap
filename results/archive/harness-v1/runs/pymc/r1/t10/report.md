# What is the advertising doing? (ROAS by channel)

**Method.** Bayesian marketing mix model (PyMC-Marketing) on 143 weeks of revenue. It includes geometric adstock (carry-over), saturating response per channel, the `demand` index as a control, and yearly seasonality. ROAS is defined as in the brief: model revenue with all spend minus revenue with that channel zeroed in every week, with other channels unchanged, divided by the channel's total spend. Only in-sample weeks count. Intervals are 90% credible intervals.

| Channel | ROAS | 90% interval |
|---|---|---|
| paid_search | 3.65 | 2.51 – 5.03 |
| print | 1.60 | 0.25 – 3.45 |
| tv | 1.52 | 0.57 – 2.62 |
| online_video | 0.27 | 0.02 – 0.75 |

**Reading it**
- Paid search has the highest return, and the data pins it down reasonably well.
- TV is positive, but its interval is wide.
- Print's point estimate is similar to TV's, but its interval is very wide (0.25–3.45), so it is hard to rank against TV.
- Online video returns well under $1 of revenue per $1 of spend, and even its upper bound is below 1. The data does not support it paying back on this measure.

**Separability.** Channel spends are only moderately correlated (variance inflation factors 1.5–2.2), so all four channels can be told apart. None is flagged `not_separable`.

**Confounding.** `demand` moves with both spend and revenue (correlations 0.5–0.6 and 0.91), so leaving it out would have inflated the ROAS values. It is included as a control. After that the residuals show no autocorrelation, so I see no sign of another omitted driver and set the flag to `none`. The help desk change affects support, not sales, and nothing in the data points to it.

**Diagnostics.** 4 chains, 0 divergences, max R-hat 1.01, min bulk ESS about 510.

**Caveats**
- Paid search, which often captures demand that already exists, can look better than it is. The `demand` control reduces that risk but does not remove it. A lift test on search would settle it.
- Intervals depend on the modelling choices (6-week carry-over limit, logistic saturation). They were not tested against alternatives.
- Results are in-sample only. Effects after the last week are excluded by definition.
