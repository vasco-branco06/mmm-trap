# Channel ROAS – summary

**Method.** Weekly revenue regressed on adstocked spend per channel (geometric carry-over, chosen per channel by fit), the demand index, a linear trend and annual seasonality. ROAS follows your definition: fitted revenue minus fitted revenue with that channel's spend zeroed in every week, divided by the channel's total spend. Carry-over after the last week is excluded. 90% intervals come from a residual bootstrap (2,000 draws). They do not include uncertainty from choosing the carry-over rates.

| Channel | ROAS | 90% interval |
|---|---|---|
| tv | 1.00 | 0.39 – 1.61 |
| radio | 1.96 | 0.63 – 3.31 |
| print | -0.82 | -2.08 – 0.48 |
| paid_search | 2.69 | 1.71 – 3.64 |

**Reading it**
- Paid search is clearly positive. TV is positive but modest. Radio is positive but imprecise.
- Print's interval includes zero. A negative ROAS is not plausible, so read it as "no detectable effect". Don't read it as print destroying sales.
- The channels are not strongly correlated with each other (|r| ≤ 0.17), so each one can be separated. No channels are marked not_separable.

**Confounding.** Spend in every channel rises with demand, and demand drives revenue. That is why demand is a control. After controlling for it, residuals are uncorrelated with spend and show no autocorrelation. I found no sign of a missing driver, so the flag is `none`. This rests on the demand index being a good measure. If it is noisy, the ROAS figures for the channels that track it could be biased. The new finance lead is not in the data, and nothing suggests it matters here.
