# MMM report

Bayesian MMM (PyMC): geometric adstock (8 weeks), saturating response per channel, controls for demand, promotion, trend and seasonality. ROAS = (sales - sales with channel at zero in all weeks) / channel spend, in-sample weeks only.

## ROAS

| channel | status | ROAS | 90% interval |
|---|---|---|---|
| tv | estimated | 1.01 | 0.40 to 2.08 |
| paid_search | estimated | 1.11 | 0.10 to 3.72 |
| affiliates | estimated | 5.33 | 1.61 to 12.58 |

## Diagnostics

- Spend correlations: {'tv': {'tv': 1.0, 'paid_search': 0.21, 'affiliates': 0.05}, 'paid_search': {'tv': 0.21, 'paid_search': 1.0, 'affiliates': 0.09}, 'affiliates': {'tv': 0.05, 'paid_search': 0.09, 'affiliates': 1.0}}
- Spend vs demand correlation: {'tv': 0.09, 'paid_search': 0.12, 'affiliates': 0.27}
- Residual vs spend correlation: {'tv': 0.02, 'paid_search': -0.0, 'affiliates': 0.0}
- Residual level shift between first and second half (in residual SDs): -0.07
- Inseparable groups: none
- Confounding flag: none. The packaging redesign is not a column in the data; a shift in residuals would point to it.

Caveats: heuristics for separability and confounding use fixed thresholds; check convergence (r_hat) before relying on the numbers.