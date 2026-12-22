# Marketing mix: ROAS by channel

**Method.** Bayesian MMM (PyMC-Marketing) on 130 weeks: geometric adstock, saturating response, yearly seasonality, and `demand` and `promotion` as controls. 4 chains x 1000 draws, R-hat <= 1.01 and ESS > 600 on the reported parameters. ROAS follows your definition. We predict revenue with the observed spend, then again with one channel's spend set to zero in all weeks, and divide the difference by that channel's total spend. Carryover past the last week is excluded. The intervals are 90% posterior intervals.

| Channel | ROAS | 90% interval |
|---|---|---|
| out_of_home | 2.02 | 0.96 – 3.27 |
| radio | 1.25 | 0.27 – 2.60 |
| paid_search | 1.18 | 0.49 – 2.10 |
| paid_social | 0.72 | 0.39 – 1.08 |

**Reading it**
- Out-of-home looks strongest. Paid social is the only channel whose interval sits mostly below 1, so it probably doesn't pay back on this data alone.
- The intervals are wide, especially for radio and paid search, so the ranking among radio, search and out-of-home is not firm.
- All four channels could be separated, so none is flagged `not_separable`. Paid social and paid search are moderately correlated (0.56), and both rise with promotions. Promotion is in the model as a control, which is what keeps it from being credited to those channels.
- Confounding flag is `none`. A plain regression's residuals show no drift or sustained level shift, including around any logo change, so nothing in the data points to a missing driver. The logo date wasn't provided, and we did not model it separately. An unobserved driver can't be ruled out. A lift test on paid social and paid search would settle it.
- Spend and promotion jumped together in 2026 Q2, so the estimates lean on that period. Treat it with caution.
