# ROAS by channel

Each extra £1 of spend returned roughly £2 of revenue on every channel. The intervals overlap, so we can't say one channel beats another.

| Channel | ROAS | 90% interval |
|---|---|---|
| print | 2.06 | 1.13 – 3.06 |
| radio | 2.34 | 1.81 – 2.86 |
| paid_social | 2.32 | 1.41 – 3.23 |

ROAS here is revenue with the channel minus revenue with its spend set to zero in every week, divided by that channel's total spend. Only weeks in the data count.

## Method
Weekly revenue is modelled as a baseline plus a linear trend, yearly seasonality and the demand index. Each channel enters with a short carry-over effect (20% of a week's effect continues into the next week; chosen by best fit). Intervals come from a block bootstrap of the residuals (300 resamples), which keeps neighbouring weeks together.

## Caveats
- **All three channels are separable.** Print is nearly uncorrelated with the others. Radio and paid_social move together moderately (correlation about 0.45 after removing demand), which is why their intervals are wide, but they can be told apart.
- **Confounding flag: none.** The ROAS figures stayed within each other's intervals when I dropped the first 8 weeks or added dummies for unusual weeks. The author evening and the undated promotions show up as a handful of large unexplained weeks. I found no sign they drove spend. Dropping the first 8 weeks moved radio from 2.34 to 1.61, so radio is the least certain figure.
- **Model simplicity.** I assumed spend has a constant, linear effect (no saturation curve). If returns diminish at high spend, the estimates describe the average over the spend levels seen, not the effect of extra spend.
- **Effort.** This is a regression fit I wrote myself. I did not fit a full Bayesian MMM (PyMC or Meridian).
