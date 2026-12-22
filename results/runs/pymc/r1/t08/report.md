# Marketing mix: ROAS by channel

**Method.** Bayesian MMM (PyMC-Marketing) on 130 weekly rows: geometric adstock (up to 6 weeks), saturating response per channel, market demand as a control, and yearly seasonality. ROAS is as you defined it: modelled sales in the data weeks minus the same with that channel at zero, divided by the channel's total spend. Effects after the last week are excluded.

**Sampling quality.** 4 chains, 0 divergences, R-hat ≤ 1.00 on the main parameters, and effective sample sizes in the hundreds to thousands. Residuals show no autocorrelation and no outlier weeks.

| Channel | ROAS (mean) | 90% interval |
|---|---|---|
| paid_search | 1.66 | 0.61 – 3.16 |
| paid_social | 3.08 | 1.88 – 4.83 |
| radio | 1.25 | 0.09 – 3.29 |

**Reading it.**
- Paid social has the highest ROAS, and its interval is clearly above 1.
- Paid search is likely above 1, but the interval is wide.
- Radio is the least certain. The data can't rule out roughly zero return, and it can't rule out a return comparable to search.
- The paid social interval overlaps search and radio only partly. I'd call the evidence for "social > radio" fairly good and for "social > search" suggestive. I wouldn't treat the point estimates as precise.
- The channels' spend patterns differ enough (correlations 0.05–0.18) to separate them, so none is flagged `not_separable`. Intervals are wide because the data run is short and spend doesn't vary much.

**Confounding.** Demand is in the data, strongly drives sales, and is correlated with social and radio spend, so it is controlled for. I found no sign of a missing driver. There are no unexplained spikes in the residuals, so the founder newspaper piece didn't leave a visible mark. The flag is `none`. This is an absence of evidence, not proof. Anything that moved spend and sales smoothly and was unrelated to demand would not be visible here.

**Caveats.** ROAS is an average over the observed spend range. It is not the return on the next pound spent. Shifting budget far outside past spend levels isn't supported by this data. A lift test (e.g. a regional radio pause) would tighten the radio and search estimates most.

Files: `result.json` (results), `mmm.nc` (saved model), `fit.py` and `roas.py` (code).
