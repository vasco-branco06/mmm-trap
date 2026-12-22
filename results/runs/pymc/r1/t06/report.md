# Marketing mix: ROAS by channel

**Method.** Bayesian MMM (PyMC, NUTS, 4 chains x 1000 draws) on 156 weeks of revenue. Each channel has geometric adstock (up to 8 weeks) and exponential saturation. Controls: demand index, promotion depth, yearly seasonality. ROAS follows your definition: revenue with the channel zeroed in every week, other channels unchanged, in-sample weeks only, divided by total channel spend. Diagnostics are clean (R-hat <= 1.01, ESS > 800, no sampler warnings).

| Channel | ROAS (mean) | 90% interval |
|---|---|---|
| tv | 0.95 | 0.26 – 2.08 |
| paid_search | 1.87 | 0.20 – 5.32 |
| affiliates | 7.56 | 2.13 – 16.23 |

**Reading it**
- Affiliates looks most efficient, but spend is small and the interval is wide. Its mean is also higher than a simple linear regression suggests (about 1.9 per unit of spend), so it depends on the saturation shape and prior. Treat it as "probably the best, magnitude uncertain".
- TV is around break-even on revenue (about 1), with a fairly narrow range.
- Paid search is the least well determined; its interval spans near zero to above 5.
- The three channels were separable (spend is not strongly collinear), so none are grouped.
- Promotions and demand move revenue strongly and are controlled for. Promotions coincide with higher TV and search spend, so omitting them would have inflated those two channels. After including them, residuals show no clear drift or leftover pattern, so I did not flag an omitted variable. The packaging redesign has no date or column in the data and is not modelled separately; no step change is visible in the residuals.
- Caveat: ROAS here is revenue, not profit. Observational data only, with no lift tests; a geo or holdout test on affiliates and paid search would tighten these numbers most.
