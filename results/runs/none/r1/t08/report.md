# ROAS by channel (weekly data, 2024-01 to 2026-06)

**Method.** Bayesian regression of weekly revenue on trend, yearly seasonality, the demand index, and each channel's spend with carry-over (geometric adstock, up to 8 weeks) and diminishing returns. ROAS follows your definition: modelled sales minus sales with that channel set to zero in every week, others unchanged, divided by that channel's total spend, in-sample weeks only. Figures are posterior medians with 90% intervals. Sampling converged (R-hat ≤ 1.01).

| Channel | ROAS | 90% interval |
|---|---|---|
| paid_social | 3.66 | 2.24 – 6.68 |
| paid_search | 1.65 | 0.50 – 4.26 |
| radio | 1.13 | 0.12 – 4.03 |

**Reading.** Paid social is clearly positive and likely the strongest. Search and radio are positive but uncertain, and their intervals overlap each other and, partly, social's. Treat the gap between search and radio as unproven. Don't make big shifts on these numbers alone.

**Separability.** Spend on the three channels is nearly uncorrelated (|r| < 0.2), and the estimated effects are not tangled together, so all three are estimated individually.

**Confounding.** Demand is in the model and explains most revenue movement. I did not flag an omitted variable: I found no unexplained pattern that I could separate from the channels' own effect. This is a judgement call. Social spend peaks (e.g. Aug-Sep 2024, Jun-Sep 2025) coincide with sales above what demand predicts, which the model credits to social. If something like the newspaper piece or a promotion fell in those weeks, social's ROAS would be overstated. Send us the dates of such events and we can add them to the model.

**Limits.** Effects after the last week are excluded, as requested. Results depend on the model form (adstock length, saturation shape).
