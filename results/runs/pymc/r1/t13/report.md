# Channel ROAS – travel insurance

**Method.** A Bayesian marketing mix model (PyMC-Marketing, weekly, 117 weeks) with geometric adstock (up to 6 weeks), logistic saturation per channel, the `demand` index as a control and yearly seasonality. ROAS follows your definition: revenue with the channel minus revenue with that channel set to zero in every week (other channels unchanged), divided by the channel's total spend, in-sample weeks only. The figures are posterior medians with 90% intervals.

| Channel | ROAS (median) | 90% interval | Total spend |
|---|---|---|---|
| affiliates | 0.61 | 0.05 – 1.99 | 16.7k |
| paid_search | 1.62 | 0.98 – 2.72 | 30.5k |
| display | 7.57 | 3.92 – 13.6 | 13.3k |

**What this says**
- Display looks the most productive per unit of spend. The interval is wide, and the estimate depends on the assumed saturation curve, so don't read the point value too literally.
- Paid search is clearly positive, with ROAS probably above 1.
- Affiliates are the weakest and least certain. The interval runs from about zero to about 2, so the data can't show that affiliates pay back.
- All three channels could be told apart (the spends are barely correlated), so none is flagged as not separable.

**Confounding.** `demand` explains most of the revenue variation (correlation 0.93), so it's essential to control for it. After that, the residuals show no drift, level shift or autocorrelation. I found nothing suggesting an omitted variable, so the flag is `none`. The work-from-home change appears to be captured by `demand`. This is a judgement from the data alone, and I haven't checked it against any experiment.

**Caveats.** Sampling diagnostics are acceptable but not perfect: R-hat is at most 1.009, minimum ESS is about 420, and there were 4 divergent transitions out of 4000. Because the figures are average returns over the observed spend range, they say nothing certain about marginal returns on the next pound spent. Lift tests would tighten the estimates, especially for affiliates and display.

Code: `scripts/fit.py` (model fit), `scripts/roas.py` (ROAS from the posterior).
