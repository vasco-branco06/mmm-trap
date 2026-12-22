# Channel ROAS: online_video, display, paid_search

## Result

| Channel | ROAS (posterior mean) | 90% interval |
|---|---|---|
| online_video | 1.03 | 0.36 – 1.75 |
| display | 1.53 | 0.39 – 2.93 |
| paid_search | 0.98 | 0.26 – 1.96 |

ROAS follows your definition. For each channel, I took revenue with actual spend minus revenue with that channel set to zero in every week, then divided by that channel's total spend. The other channels were left as they were. Only the 104 weeks in the data count, so carryover after the last week is excluded.

**The intervals overlap heavily, so don't read the ranking as settled.** Display has the highest mean, but its interval is the widest and covers the other two channels' ranges. All three channels probably return somewhere around $1 of revenue per $1 spent. The data support "roughly break-even to modestly positive" for each channel. They don't support moving a lot of budget between channels.

## Method

- **Model:** Bayesian MMM (PyMC-Marketing 1.6) on weekly revenue. It uses geometric adstock with up to 6 weeks of carryover, logistic saturation per channel, yearly seasonality, and `demand` as a control.
- **Sampling:** 4 chains × 1000 draws, with 0 divergences in the final fit. R-hat was at most 1.01 and bulk ESS was at least about 800.
- **Fit:** R² is about 0.92. Media explains only about 6.6% of revenue. Most sales come from baseline and from `demand`, which has a strong, tightly estimated effect.

## Can the channels be told apart?

Yes, so all three are `estimated`. Spend on the three channels is correlated (0.56–0.70). Even after accounting for demand and the other channels, the variance inflation factors are only about 2 to 2.4. Posterior ROAS draws are only mildly negatively correlated between channels (−0.2 to −0.5). That is the usual trade-off between channels, not a failure to separate them. The wide intervals come mostly from the small media effect relative to the noise, not from the channels being merged.

## Confounding: flag is "none"

- Spend is clearly driven by demand. Weeks with high demand have high spend on all channels. `demand` is in the data and in the model, so that confounding is handled.
- I looked for something missing that moves both spend and sales. The residuals show no autocorrelation, no drift or level shift across quarters, and no correlation with any channel's spend (all |r| < 0.02). They also show no correlation with next week's spend, which would suggest spend reacting to an unseen shock.
- **Limit:** I can't rule out a missing variable that is unrelated to spend, such as the showroom repaint and new signs. The data don't say when that happened, and I found no step change that matches it. If it was done during the period, please send the date. A change that coincided with a spend burst could be wrongly credited to media.

## Caveats

- ROAS is average return over the observed spend range. It isn't the return on an extra dollar, which will be lower where a channel saturates. Don't extrapolate far beyond observed weekly spend.
- Saturation and carryover are only weakly pinned down by 2 years of data, which is part of why the intervals are wide.
- A lift test or a deliberate spend change on one channel would narrow these ranges most.
