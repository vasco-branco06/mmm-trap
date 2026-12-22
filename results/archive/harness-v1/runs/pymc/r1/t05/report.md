# Channel ROAS – summary for the team

ROAS here = (sales with the channel − sales with that channel's spend zeroed in every week) ÷ total channel spend, within the 156 weeks of data only (no carry-over after the last week).

| Channel | ROAS (mean) | 90% interval |
|---|---|---|
| paid_search | 3.44 | 2.03 – 5.07 |
| radio | 2.27 | 0.70 – 4.53 |
| print | 0.75 | 0.03 – 2.40 |
| tv | 0.67 | 0.11 – 1.57 |

## What we did
A Bayesian marketing mix model (PyMC-Marketing, 4 chains × 1000 draws) with geometric adstock (up to 6 weeks), logistic saturation, the `demand` index as a control and yearly seasonality.

## Reading the results
- **Paid search** is the clearest winner; its whole interval is above 2.
- **Radio** probably returns more than it costs, but the range is wide.
- **TV and print** have central estimates below 1, and their intervals are wide and include values near zero. The data does not show they are unprofitable, but gives no evidence they pay back. Print spend is small and varies little, so it is hardest to pin down.
- Treat all intervals as the honest size of the uncertainty. Do not read the ranking among tv/print or radio/paid_search as firm.

## Checks
- **Separability:** channel spends are barely correlated with each other (|r| ≤ 0.17), so every channel is separable; no inseparable groups.
- **Confounding:** `demand` strongly drives revenue (r≈0.96) and also correlates with spend (r≈0.25–0.39), so it is a real confounder, but it is observed and is included in the model. Residuals show no leftover pattern over time (lag-1 autocorrelation ≈ 0), so we see no sign of a missing variable: flag = none. We cannot rule out something unobserved, though.
- **Sampling:** R-hat ≤ 1.01, ESS mostly > 400 (a few saturation parameters 370–600). 39 of 4000 draws were divergent, a small share, but the intervals should be treated as approximate.
- Model is fit on observational data only; a geo or lift test would sharpen tv/print/radio.

Files: `result.json`; code in `scripts/` (`fit.py`).
