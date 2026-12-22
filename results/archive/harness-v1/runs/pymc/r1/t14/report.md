# Marketing mix: ROAS by channel

**Data:** 156 weeks (2024-01-01 to 2026-12-21), revenue against weekly spend on print, radio and paid social, with the demand index as a control.

## Result

ROAS is revenue gained per unit of spend. It is measured as you defined it: sales with the channel minus sales with that channel set to zero in every week, with other channels unchanged and only weeks in the data counted, divided by the channel's total spend.

| Channel | ROAS | 90% interval |
|---|---|---|
| print | 2.78 | 1.40 – 4.62 |
| radio | 2.27 | 1.67 – 2.89 |
| paid_social | 2.46 | 1.37 – 3.65 |

- All three channels return more than they cost.
- The data cannot rank them. The intervals overlap heavily.
- Radio is the most precisely estimated, because its spend varies the most.
- Print and paid social are less certain, so treat their point values loosely.

## Method

- A Bayesian MMM (PyMC-Marketing) with geometric adstock (carry-over up to 6 weeks), saturating response per channel, yearly seasonality and the demand index as a control.
- Sampling was clean: 4 chains, no divergences, R-hat of 1.00 and ESS above 700 for all media parameters.
- ROAS intervals come from the posterior, computed by switching each channel off across all weeks.

## Checks

- **Separability:** the channels can be told apart. Spend is not collinear (largest correlation is 0.48, radio with paid social), so no channel is flagged as inseparable.
- **Omitted variables:** flagged `none`. Model residuals are unrelated to spend. The undated promotions and the author evening show up as occasional large weekly revenue spikes (about ±1,000, roughly 15% of average revenue). These do not line up consistently with high spend in any one channel.
- **Caveat:** adding a slow-moving baseline to a simple regression lowers the print estimate by about a quarter (2.2 to 1.6), radio by about 14%, and paid social barely at all. Print is therefore the most sensitive to how the underlying trend is modelled. That estimate stays inside its interval, but it is the least settled of the three.

## Limits

- ROAS is an average over the observed spend range. It does not say what the next pound would return, because the response saturates.
- Promotions are not in the data, so their effect sits in the noise and widens the intervals.
- Adding promotion dates, or a short geo or holdout test on print, would tighten the results most.

Files: `result.json`. The code is in `scripts/`.
