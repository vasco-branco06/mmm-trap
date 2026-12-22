# Marketing mix: ROAS by channel

**Method.** Bayesian MMM in PyMC (NUTS, 4 chains x 1000 draws). Weekly revenue is modelled from a baseline, the demand index, annual seasonality (2 Fourier pairs), and each channel's spend after geometric adstock (8-week window) and exponential saturation. ROAS follows your definition: modelled sales minus sales with that channel set to zero in every week, divided by total channel spend. Other channels are unchanged, and only effects inside the data window count. Diagnostics are clean: R-hat <= 1.01, ESS >= 700, and divergences were not checked because the final diagnostics line crashed, so I didn't see that count. The sampler reported no warnings.

**Results (median, 90% interval; revenue per $1 spent)**

| Channel | ROAS | 90% interval |
|---|---|---|
| paid_search | 0.69 | 0.09 – 2.04 |
| online_video | 3.60 | 1.64 – 6.17 |
| podcast | 3.10 | 0.36 – 8.89 |

**Reading it.**
- Online video is the clearest winner. Its interval is well above 1.
- Paid search is probably the weakest. Its spend is the largest (about 300/week), and the central estimate is below 1. The interval still reaches about 2, so the data doesn't prove it loses money.
- Podcast looks strong but is very uncertain. Its spend is small and varies little, so the interval is wide, and the data can't rule out a return near zero.
- The three channels' spend is nearly uncorrelated (|r| <= 0.12), so the channels can be told apart. None is flagged as inseparable.
- Demand is the main sales driver. Spend is almost unrelated to demand (|r| ≈ 0.1), so I found no sign of an omitted variable moving both spend and sales. The flag is "none". This is a judgement from the available data, not proof.

**Caveats.**
- The brief mentions an accountant change. Quarterly spend averages show no obvious scale break, and I didn't test for a break within a quarter. If spend was recorded differently before and after the change, the ROAS values would be off.
- Results depend on the assumed adstock and saturation forms and on weakly informative priors. With 104 weeks, the intervals are wide, so use them for ranking rather than precise budgets.
- No lift tests were available to anchor the estimates.
