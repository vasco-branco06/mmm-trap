# ROAS by channel (weekly data, Jan 2024 – Dec 2025)

Method: Bayesian regression of revenue on demand, a time trend, and each channel's spend (with carry-over/adstock and diminishing returns). ROAS = (sales − sales with that channel at zero in every week) / total channel spend, within the data window only. Intervals are 90%.

| Channel | ROAS (median) | 90% interval |
|---|---|---|
| paid_search | 0.61 | 0.06 – 1.97 |
| online_video | 4.71 | 2.20 – 7.34 |
| podcast | 3.68 | 0.34 – 10.44 |

## What this says
- **online_video** is the clearest winner: even the low end of its interval is above 2.
- **paid_search** is the biggest spend and probably returns less than 1 of revenue per 1 spent. Its interval is wide, but most of it is below 2. It is the best candidate to cut.
- **podcast** looks good on average but is very uncertain (spend is small and noisy), so don't treat 3.7 as precise.

## Checks
- Channels are separable: spend is almost uncorrelated across channels (VIF about 1), so none are flagged `not_separable`.
- No sign of an omitted variable: spend is nearly uncorrelated with demand (at most 0.11) and with the model residuals (|r| at most 0.05). There is no level shift between the first and second half of the data, so the accountant change doesn't show up in the numbers.
- Demand explains most of the revenue swings (r = 0.88), which is why the channel effects are hard to pin down.
- Caveats: results depend on the assumed adstock and saturation shapes. This is one fitted model, not a sensitivity sweep.
