# What is the advertising doing? ROAS by channel

## Result (weekly data, 2024-01-01 to 2026-09-21, 140 weeks)

| Channel | ROAS (mean) | 90% interval |
|---|---|---|
| paid_search | 4.6 | 3.3 – 6.2 |
| print | 2.1 | 0.2 – 5.2 |
| tv | 2.0 | 0.9 – 3.2 |
| online_video | 0.6 | 0.0 – 1.7 |

ROAS is defined as in the brief: revenue with the channel minus revenue with that channel's spend set to zero in every week, divided by the channel's total spend. The other channels stay as they were, and only effects inside the data window count.

## Takeaways
- **Paid search** clearly pays back, and it is the best-measured channel.
- **TV** most likely pays back (the interval's low end is just under 1), but the return is modest.
- **Print** has a similar average to TV, but the data cannot pin it down: the interval runs from almost nothing to over 5.
- **Online video** shows the weakest return. Its best estimate is below 1, but the interval is wide and includes values around 1.5. Treat it as "no evidence of payback", not as proven zero.

## Method
- Bayesian model of weekly revenue (PyMC). Each channel has a carry-over effect that decays over weeks (adstock, up to 8 weeks) and diminishing returns (saturation). Demand is included as a control. The ROAS intervals are the 5th–95th percentiles of the posterior.
- Sampling converged (R-hat 1.00, high effective sample size).
- The scripts are in `scripts/`.

## Separability
Channel spends are only moderately correlated (pairwise 0.4–0.6, condition number about 2.8). The data can therefore tell all four channels apart, and none are marked `not_separable`. The wide print and online_video intervals come from low or noisy spend variation, not from overlap with other channels.

## Confounding
Spend rises with demand (correlation about 0.5–0.6). Demand is in the data, so the model controls for it, and this matters: without it the channels' effects would be overstated. After controlling for demand and adstocked spend, the residuals have no autocorrelation and almost no correlation with any channel's spend (at most 0.12 for paid_search). I found no sign of an unobserved driver of both spend and sales, so the flag is `none`. Paid search shows the largest leftover correlation, so its estimate is the most exposed to something unmeasured, though the evidence is weak.

## Caveats
- The model structure (adstock length, saturation shape, priors) shapes the numbers, especially for print and online_video.
- The help-desk tool change doesn't affect this analysis, since support isn't in the data.
- Observational data cannot match what a spend-cut or geo test would show. A test on print or online_video would narrow their intervals most.
