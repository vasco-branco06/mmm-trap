# Channel ROAS – summary

**Method.** Weekly revenue was regressed on each channel's spend (with a geometric carry-over/adstock effect, decay chosen from the data) and on the demand index. ROAS is computed as you defined it: the fitted revenue with all spend minus the fitted revenue with that channel set to zero, divided by that channel's total spend. Only weeks in the data count. 90% intervals come from a residual bootstrap that also re-selects the carry-over settings.

| Channel | ROAS | 90% interval |
|---|---|---|
| paid_search | 2.46 | 1.70 to 3.87 |
| radio | 1.43 | 0.31 to 2.93 |
| tv | 1.27 | 0.46 to 1.92 |
| print | -0.94 | -3.36 to 1.23 |

**Reading it**
- Paid search looks the strongest, and its interval stays clearly above 1.
- TV and radio look positive, but their intervals are wide, so don't rank them against each other.
- Print can't be distinguished from zero. The negative point estimate isn't credible as a real effect (print can't reduce sales). Read it as "no detectable return", not as "print hurts". Print spend is small and varies little, so the data have little to learn from.
- All four channels could be separated. Their spends are only weakly correlated, so none is flagged `not_separable`.

**Demand matters.** Demand explains most of the weekly revenue swings (correlation about 0.96). Spend on every channel also rises with demand (correlation 0.25 to 0.39). A naive comparison of spend and sales would therefore overstate every channel's return. Including demand as a control removes that bias.

**Confounding check.** After controlling for demand, the residuals show no leftover link to current spend, no autocorrelation, and no trend or yearly pattern. I found no sign of a missing driver of both spend and sales, so the flag is `none`. This check can only catch effects that show up in these columns.

**Caveats**
- The model assumes each channel's effect is linear. Adding diminishing-returns terms did not improve the fit, but spend ranges are narrow, so the data can't say much about saturation.
- Effects that arrive after the last week are excluded, as requested.
- With about 3 years of weekly data, treat these as directional. Where an interval is wide, a spend-variation test (such as a geo or time-based holdout) would be the way to firm it up.

Files: `result.json` (numbers), `scratch/` (analysis scripts).
