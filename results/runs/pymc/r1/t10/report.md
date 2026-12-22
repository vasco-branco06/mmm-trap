# Advertising ROAS – summary

**Model:** Bayesian MMM (PyMC-Marketing): geometric adstock (up to 6 weeks), logistic saturation, yearly seasonality, and `demand` as a control. 143 weeks, NUTS with 4 chains × 1000 draws. R-hat ≈ 1.00, ESS above 400 for all key parameters, 2 divergences out of 4000 draws.

**ROAS** (revenue gained per unit of spend, from setting that channel's spend to zero in every week, other channels unchanged, only in-sample weeks counted):

| Channel | ROAS (mean) | 90% interval |
|---|---|---|
| paid_search | 3.69 | 2.50 – 5.06 |
| print | 1.60 | 0.25 – 3.43 |
| tv | 1.56 | 0.64 – 2.63 |
| online_video | 0.26 | 0.02 – 0.73 |

**Reading it**
- Paid search is clearly the strongest. Online video looks weakest, and its interval is close to zero.
- Print's interval is very wide, so we can't say whether it beats TV.
- Channels are only moderately correlated (each is 40–57% explained by the others plus demand), so all four could be separated and none is flagged `not_separable`.
- Demand is a strong driver of revenue and is correlated with spend, so it is controlled for. Residuals showed no autocorrelation and only a mild drift (correlation −0.2 with time), so I don't flag an omitted variable (`none`). It can't be ruled out, because anything unmeasured that moves both spend and sales would bias these numbers.
- The help desk tool change should not affect sales or ad spend, and it was not used.
- Intervals reflect the chosen model form (adstock length, saturation curve). They are observational estimates, not experimental results. Lift tests would tighten them.
