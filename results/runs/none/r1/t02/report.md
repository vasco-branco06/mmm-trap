# Channel ROAS – summary

**Method.** Weekly revenue was modelled as a baseline + the demand index + each channel's spend with carry-over (geometric adstock, decay ≈ 0.6/week, picked by fit). ROAS follows the brief: revenue with actual spend minus revenue with that channel set to zero in all weeks (other channels unchanged, only in-sample weeks), divided by the channel's total spend. 90% intervals come from a block bootstrap of the residuals (500 draws).

| Channel | ROAS | 90% interval |
|---|---|---|
| tv | 2.48 | 2.03 – 2.87 |
| out_of_home | 1.34 | 0.45 – 2.28 |
| paid_social | 0.82 | -0.39 – 2.00 |
| paid_search | 0.42 | -0.74 – 1.60 |

**Reading.**
- TV clearly pays its way (about £2.5 per £1, interval well above 1).
- Out of home is probably positive, but the interval is wide.
- Paid social and paid search are uncertain. The data cannot say whether they pay back; their intervals include zero and 1.
- Channels are separable: spend correlations between them are only ~0.2–0.35, so none are flagged as inseparable.

**Confounding.** Demand moves both spend (correlation 0.5) and revenue (0.92), so it is controlled for; leaving it out would inflate every ROAS. After controlling, residuals show no correlation with spend or over time, so I see no sign of a further omitted driver (flag: none).

**Caveats.** The app launch date isn't given. A simple step or trend term made little difference, but it is not modelled explicitly. Saturation was not modelled (linear response), so ROAS is an average over the observed spend range. Intervals reflect only statistical noise within this model.
