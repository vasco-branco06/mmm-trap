# Channel ROAS – summary

**Method.** Bayesian MMM (PyMC-Marketing): geometric adstock (max 6 weeks), logistic saturation, yearly seasonality, a linear trend, and the `demand` index as a control. 4 chains x 1000 draws. ROAS follows your definition: sales minus sales with that channel's spend set to zero in every week, divided by total spend. Carry-over past the last week is excluded. Intervals are 90% posterior intervals.

| Channel | ROAS | 90% interval |
|---|---|---|
| tv | 3.07 | 2.32 – 3.91 |
| paid_search | 0.76 | 0.05 – 1.97 |
| out_of_home | 0.96 | 0.10 – 2.22 |
| paid_social | 1.00 | 0.09 – 2.54 |

**Reading.**
- TV is the only channel clearly above break-even (revenue per unit of spend > 1). Its whole interval is well above 1.
- Search, out-of-home and social are each estimated near 1, with very wide intervals (roughly 0 to 2.5). The data can't say whether they pay back. They are not "bad", just not measured precisely.
- Channels are not collinear (condition number about 5), so all four are separable. Their wide intervals come from small effects against noise, not from overlap.

**Demand is a confounder.** Demand moves with both spend (correlation about 0.5) and revenue (0.92). A model without it overstates every channel by 2–4x (for example, a naive regression gives ROAS of about 3–4.5 for all four). Controlling for it is essential. I set the confounding flag to `none` because the demand index is in the data and the residuals after controlling for it show no drift. If the index is a noisy proxy for true demand, some bias could remain.

**Caveats.**
- The app launch date isn't given. I didn't model a step for it. The trend term and the demand control absorb a smooth change, but a sharp launch effect could leak into the channel estimates.
- Diagnostics: R-hat ≤ 1.01 everywhere, 4 divergences out of 4000 draws, and the lowest ESS (TV saturation) about 340. This is acceptable but slightly under the usual 400 target.
- The saturation curve shape is an assumption. I didn't compare alternatives or test a holdout.
- A lift test or geo experiment on search, out-of-home and social would tighten them most.
