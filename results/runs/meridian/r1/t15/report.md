# Channel ROAS summary

**Method.** Weekly revenue regressed on the demand index plus each channel's spend with geometric carry-over (adstock; decay chosen by AIC: search 0.8, video 0.4, podcast 0.8). ROAS follows your definition: effect of each channel's spend within the data weeks only, divided by its total spend. Intervals are 90%, from the coefficient uncertainty. Run with plain least squares and numpy, not Meridian or PyMC.

| Channel | ROAS | 90% interval |
|---|---|---|
| paid_search | 0.74 | -0.42 to 1.85 |
| online_video | 2.27 | 0.96 to 3.57 |
| podcast | 6.17 | 2.41 to 9.97 |

**Reading it**
- Podcast and online video clearly return more than they cost (intervals above 0; video's lower end is about 1). Podcast looks strongest but has the widest interval and the smallest spend, so treat the size loosely.
- Paid search is the biggest spend, and the data cannot show it pays back: its interval includes zero and breakeven (1.0). It is the one to scrutinise first.
- The channels' spends are essentially uncorrelated with each other (|r| ≤ 0.12), so each can be separated. No channel is flagged as not separable.
- Demand explains most of the revenue movement (r = 0.88). It is in the data and is controlled for.
- Confounding: none flagged. Residuals show no link to spend and no sign of a level shift in spend or revenue across the year, including around the accountant change. This can only rule out things visible in the data.

**Caveats.** The model is linear, with no saturation curve, so ROAS is an average and does not predict returns from extra spend. Decay rates were picked from a coarse grid and the intervals do not include that choice's uncertainty, so they are probably somewhat too narrow. Two years of weekly data is a small sample.
