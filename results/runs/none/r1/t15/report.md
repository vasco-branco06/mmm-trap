# ROAS by channel

Model: Bayesian weekly regression of revenue on demand, a gentle trend, and each channel's spend with carryover (geometric adstock, up to 8 weeks). ROAS is computed as you defined it: predicted revenue minus predicted revenue with that channel at zero in every week, divided by the channel's total spend. Only the weeks in the data count. Sampling converged (R-hat ≤ 1.005).

| Channel | ROAS | 90% interval |
|---|---|---|
| paid_search | 0.49 | 0.06 – 1.15 |
| online_video | 3.02 | 1.58 – 4.50 |
| podcast | 3.20 | 0.37 – 7.78 |

- **Paid search** returns less than it costs (about 0.5 per dollar). The interval is mostly below 1, though the top end approaches break-even. It is the biggest spend and the weakest performer.
- **Online video** is clearly positive, and its interval is fairly tight.
- **Podcast** looks as good as video on average, but it is small and noisy, so the interval is very wide. The data shows a positive effect but can't pin down its size.
- **Separability:** the channels' spends are nearly uncorrelated (|r| ≤ 0.12), and their effects are not entangled in the fit. All three are estimated separately.
- **Confounding:** demand, which is observed, explains most of the swings in revenue and is controlled for. Residuals show no relationship with spend and no leftover pattern over time, so I found no sign of a missing driver (flag: none). I can't rule out one that is invisible in this data.

Caveats: carryover and effect shape (assumed linear, no saturation) are modelling choices. Effects after the last week are excluded, as requested. I found no visible break in spend levels around an accounting change, but I couldn't check how spend was recorded.
