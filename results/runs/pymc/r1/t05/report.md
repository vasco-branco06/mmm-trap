# Marketing mix: ROAS by channel

**Method.** Weekly revenue regressed on the four channels' spend plus the `demand` index (156 weeks). Linear model, so ROAS is each channel's coefficient (revenue with the channel minus revenue with it set to zero, over its spend). 90% intervals are ±1.645 standard errors. Residuals show no week-to-week autocorrelation (0.01), so no carry-over was modelled, and nothing arrives after the last week.

| Channel | ROAS | 90% interval |
|---|---|---|
| paid_search | 2.55 | 1.60 to 3.51 |
| radio | 1.09 | 0.31 to 1.88 |
| tv | 0.27 | -0.05 to 0.58 |
| print | -1.37 | -2.71 to -0.02 |

**Key points**
- Demand matters a lot. Spend rises in high-demand weeks, so without the demand control every channel looks 3-10x better (e.g. print ROAS about 8 instead of -1.4). The estimates above control for it.
- All four channels can be told apart (each is only weakly explained by the others), so none is marked not_separable.
- Print's negative ROAS is not believable as a real effect (ads do not reduce sales). Read it as "no detectable benefit", probably noise or a slight misfit. Its interval barely excludes zero. TV's effect is small and not clearly different from zero.
- Paid search is the clearest performer, then radio.
- Confounding flag: "none". The main driver we could see (demand) is in the data and accounted for, and the model fits well (R² 0.94) with clean residuals. We cannot rule out unseen drivers, but there is no evidence of one. The new finance lead is not a data variable and does not affect this.
- Caveat: the linear form ignores diminishing returns, so ROAS is an average over the observed spend levels.
