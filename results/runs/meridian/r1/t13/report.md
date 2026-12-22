# ROAS by channel

Model: weekly revenue regressed on the demand index plus each channel's adstocked spend (carryover decay chosen from 0–0.6 per channel). ROAS is the in-sample counterfactual you defined: revenue with the channel's spend set to zero in all weeks, other channels unchanged, divided by that channel's total spend. Effects after the last week are excluded. The 90% intervals come from a residual bootstrap (300 resamples).

| Channel | ROAS | 90% interval |
|---|---|---|
| affiliates | 0.70 | -0.68 to 1.90 |
| paid_search | 1.12 | 0.79 to 1.76 |
| display | 4.47 | 2.93 to 5.56 |

- Display has clearly the highest return. Paid search probably returns about 1 and is only marginally above break-even. Affiliates is not distinguishable from zero. The interval is wide, so the data neither supports nor refutes spend there.
- The three channels' spend is not collinear (pairwise correlations are about 0.1–0.2), so each channel is separable.
- Confounding: demand is in the data and explains most of the revenue variation (correlation 0.93). It is also correlated with spend, so it is controlled for. Residuals show no trend, no seasonality pattern and no autocorrelation, so I do not suspect an omitted variable. The work-from-home change affects the team, not customers, and nothing in the data indicates it moved spend and sales.
- Caveats: the model is linear, with no saturation curve, and uses only 117 weeks. The adstock grid is coarse. Treat the intervals as approximate.
