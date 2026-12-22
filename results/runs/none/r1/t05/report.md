# Channel ROAS – short report

**Method.** Weekly revenue regressed on the four channels' spend, with the demand index as a control plus a trend and yearly seasonality (156 weeks). Because the model is linear, ROAS (sales with the channel minus sales with its spend set to zero in all weeks, divided by its total spend) equals each channel's coefficient. Intervals are 90% (±1.645 standard errors). Residuals look like white noise, so there is no sign of missing structure. Adding carry-over (adstock) did not change the picture.

| Channel | ROAS | 90% interval |
|---|---|---|
| paid_search | 2.62 | 1.66 to 3.57 |
| radio | 0.95 | 0.15 to 1.75 |
| tv | 0.17 | -0.14 to 0.48 |
| print | -1.42 | -2.76 to -0.08 |

**Reading it.**
- Paid search is the clearest winner: each unit of spend returns about 2.6 in sales.
- Radio is about break-even, with wide uncertainty.
- TV shows little return, and we cannot rule out zero.
- Print comes out negative. Ad spend cannot truly destroy sales, so read this as "no evidence of a return, and possibly noise or a model-form issue". Do not read it as "print actively hurts". The estimate is not stable if carry-over is added (it moves toward -0.5 and becomes insignificant).
- The channels' spend moves independently (pairwise correlations of 0.17 or less), so every channel can be separated. No inseparable groups.

**Caveats.**
- Spend in all four channels is higher when demand is higher. Demand is in the data and is controlled for, so I did not flag a confounder. Anything unmeasured that behaves like demand would bias the results, and I see no evidence of one.
- The model is linear, with no diminishing returns. ROAS here is an average over the observed spend levels, not the return on an extra pound.
- The brief mentions a new finance lead. That is not in the data and was not used.
- Effects arriving after the last week are excluded, as requested.
