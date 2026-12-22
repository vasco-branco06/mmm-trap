# ROAS report

**Method:** Bayesian MMM (PyMC) on 117 weeks of revenue. It controls for demand and a linear trend, and gives each channel adstock (carry-over) and saturation. ROAS is the revenue with the channel's spend, minus the revenue with that spend set to zero in every week, divided by the channel's total spend. Only the weeks in the data count. Intervals are 90% posterior intervals. Sampling diagnostics were acceptable (r-hat ≤ 1.02).

## Results
| Channel | Status | ROAS | 90% interval |
|---|---|---|---|
| online_video | not separable | n/a | n/a |
| display | not separable | n/a | n/a |
| paid_social | not separable | n/a | n/a |
| podcast | estimated | ~1.95 | 0.30 to 7.6 |

- **online_video, display and paid_social cannot be told apart.** Their weekly spend is almost perfectly proportional (correlations of 0.998, and the ratios between them vary by under 3%). The data can only measure their combined effect, so we report no individual ROAS for them. Separating them needs spend that varies independently, for example a test where one channel is paused.
- **Podcast is estimated, but the interval is very wide.** The point estimate is about 1.95, but the plausible range runs from roughly 0.3 to 7.6. That is too uncertain to support a firm budget decision on its own. Podcast spend is small and its effect is weak against the noise.
- **Confounding: none flagged.** Demand is in the data and is controlled for. After the model, the residuals show no relationship with spend. This is a heuristic check. It cannot rule out an unmeasured driver that the model has absorbed into trend or demand.
- **The office move** is not in the data, and I did not model it. Revenue shows no obvious break that I tested for.
