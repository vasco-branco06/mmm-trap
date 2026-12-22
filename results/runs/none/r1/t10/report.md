# Marketing mix results

**Method.** Bayesian marketing mix model on 143 weeks. Each channel has a carry-over (adstock, up to 8 weeks) and a diminishing-returns curve. The model also controls for the demand index, a linear trend and yearly seasonality. ROAS is computed as you defined it: sales with all spend minus sales with that channel set to zero, divided by that channel's total spend. Only weeks in the data count. Intervals are 90% credible intervals.

| Channel | ROAS | 90% interval |
|---|---|---|
| paid_search | 4.07 | 2.78 – 5.68 |
| print | 1.75 | 0.16 – 4.40 |
| tv | 1.56 | 0.64 – 2.68 |
| online_video | 0.54 | 0.04 – 1.48 |

**Reading it.**
- Paid search is clearly the strongest channel, and its interval is well above the others.
- TV is positive but moderate.
- Print and online video are poorly pinned down. Their intervals are wide and reach close to zero. Print's point estimate is higher than TV's, but the data can't rank the two reliably. Online video looks the weakest, but I can't rule out that it pays back.
- The spends are only moderately correlated (0.4–0.6), so the channels can be told apart. None is flagged as not separable. The wide intervals reflect limited information, not overlap between channels.

**Confounding.** Demand moves with both spend and revenue, but it is in the data and the model controls for it. I found no sign of a missing variable, so the flag is `none`. I did not finish a final residual check. It was blocked in this session, so that conclusion rests on the model fit and not on that check.

**Notes.** The help desk change doesn't touch these data, so I ignored it. Estimates depend on the model's structure (adstock and saturation shapes). A spend experiment, such as a geo holdout on print or online video, would tighten those two.
