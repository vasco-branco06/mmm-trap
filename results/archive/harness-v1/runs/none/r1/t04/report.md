# Marketing mix: ROAS by channel

## Result (104 weeks, Jan 2024 – Dec 2025)

ROAS = (sales with the channel − sales with that channel's spend set to zero in every week) / total spend on the channel. Only weeks in the data count.

| Channel | ROAS (median) | 90% interval |
|---|---|---|
| online_video | 1.48 | 0.64 – 2.50 |
| display | 2.41 | 0.46 – 6.14 |
| paid_search | 1.87 | 0.50 – 4.39 |

## Method

Bayesian model of weekly revenue: a baseline, a linear effect of the demand index, and for each channel a carry-over (adstock, up to 8 weeks) followed by a saturating response curve. The ROAS draws come from re-predicting revenue with each channel zeroed in turn and the other channels unchanged. Estimated carry-over is short (about 0.3–0.4 weekly retention). The sampler converged (R-hat 1.00, no divergences).

## How far to trust it

- **All three are estimated and none is merged with another.** Spend moves together with demand (correlation 0.6–0.7), but the demand index is in the model, and the ROAS draws of the channels are only weakly correlated (−0.15 to −0.28), so the data does tell them apart. They are told apart imprecisely.
- **The intervals are wide.** Display is the most uncertain (0.5 to 6.1). Its point estimate is the highest, but the data do not show it is better than the other two. All three intervals overlap heavily. The only reasonably safe reading is that each channel probably returns somewhere between about 0.5 and 4 in revenue per unit of spend, with online_video the best pinned down.
- **Priors matter.** With 104 weeks and correlated spend, the saturation and carry-over settings are only partly identified by the data, and that feeds into the intervals.
- **Omitted variable: none flagged.** Residuals show no autocorrelation and no clear drift, and they are almost uncorrelated with spend (r ≈ 0.07–0.11). The showroom repaint and new signs are not in the data and have no date, so I could not model them. A one-off effect of that kind would show up as a shift in sales that spend and demand don't explain, and I found none. This is the absence of evidence, not proof, so if the work happened during these two years, it is worth giving us the dates.
- Effects after the last week are excluded, as requested.

Code: `analysis/m.py`.
