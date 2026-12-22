# Marketing mix: ROAS by channel

**Method.** Bayesian weekly model (PyMC, 104 weeks): revenue = baseline + demand effect + each channel's response. Each channel has a short carry-over (adstock) and diminishing returns. ROAS follows your definition: modelled sales minus modelled sales with that channel set to zero in every week, divided by the channel's total spend. Only weeks in the data count. Intervals are 90% credible intervals. The posterior median is reported as the point estimate (the mean is higher for paid search and podcast because of right skew).

| Channel | ROAS (median) | 90% interval |
|---|---|---|
| paid_search | 0.80 | 0.11 – 3.25 |
| online_video | 5.09 | 2.46 – 9.55 |
| podcast | 5.53 | 0.92 – 15.8 |

**What this says**
- **Online video** is the clearest winner. Even the low end of its interval is well above 1.
- **Podcast** looks about as good, but it is a small spend with a very wide interval. It is probably worth keeping, but we can't say how good it is.
- **Paid search** is the biggest spend, and its median ROAS is below 1. The data can't rule out a return above 1 (the interval reaches about 3), but it is the channel where the evidence for value is weakest.
- Channel spends are nearly uncorrelated with each other (|r| ≤ 0.12), so the data can separate the channels. None are flagged as inseparable.
- Intervals are wide because spend varies only modestly week to week, and revenue is mostly driven by demand.

**Confounding.** Flag: `none`. Demand, which is observed, explains most of revenue's movement (r = 0.88). It is almost uncorrelated with spend (|r| ≤ 0.11), and the model residuals show no pattern against spend or time. I found no evidence of a hidden driver of both spend and sales. This is a check on the data we have, not a proof.

**Caveats**
- The accountant change is not visible in the data. Average spend per channel is stable across the two years, so I made no adjustment for it. If it changed how spend was recorded, the ROAS levels could shift.
- The functional forms (geometric carry-over, exponential saturation) are assumptions, and the priors matter for the wider intervals, especially podcast.
- Treat these as guidance for ranking channels, not as precise figures. A budget test, such as pausing or varying paid search in some regions, would settle the paid search question.

Code is in `scripts/`.
