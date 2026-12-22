# Channel ROAS – summary for the team

**Method.** Bayesian marketing-mix model (PyMC) on 156 weekly rows. Each channel has a short carry-over (adstock, about 1–2 weeks) and diminishing returns. The model also includes the demand index and a linear trend, with a robust (Student-t) error term. ROAS is computed as you defined it: sales with the observed spend minus sales with that channel set to zero in all weeks (other channels unchanged), divided by that channel's total spend. Only effects inside the data window count. The chains converged (R-hat ≈ 1.00).

| Channel | ROAS (median) | 90% interval |
|---|---|---|
| print | 2.29 | 0.85 – 4.16 |
| radio | 2.62 | 1.86 – 3.61 |
| paid_social | 2.89 | 1.63 – 4.48 |

**Reading the results.**
- All three channels look positive. The intervals overlap heavily, so the data do **not** show that any one channel is better than another.
- Radio is the most precisely estimated. Print is the least, because its spend moves less in step with sales.
- The channels' spend patterns are different enough to estimate them separately (pairwise correlations of 0.08–0.48), so none is marked `not_separable`.

**Caution: suspected omitted variable.** Sales are well above what demand and trend explain in weeks where spend on several channels spikes together. Examples are the weeks of 2026-07-06, 2025-06-30 and 2025-02-24. This fits the undated price promotions and possibly the author evening. They would raise sales and probably spend at the same time, and they are not in the data. If so, part of the effect credited to advertising belongs to those events, and the ROAS values above could be too high. Treat the intervals as optimistic. If you can recover the promotion and event dates, add them as a control and I'd re-run the model.
