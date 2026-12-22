# Marketing mix report

Model: Bayesian MMM (PyMC), weekly revenue ~ demand + trend + adstocked, saturating channel effects. ROAS = (fitted revenue - revenue with that channel zero in all weeks) / total channel spend, in-sample weeks only, other channels unchanged. Intervals are 90% posterior.

| channel | status | ROAS | 90% interval |
|---|---|---|---|
| affiliates | estimated | 0.75 | 0.06 to 3.28 |
| paid_search | estimated | 2.25 | 1.24 to 3.92 |
| display | estimated | 7.81 | 4.48 to 12.31 |

## Diagnostics
- Spend correlations:

             affiliates  paid_search  display
affiliates         1.00         0.11     0.09
paid_search        0.11         1.00     0.18
display            0.09         0.18     1.00

- VIF: {'affiliates': np.float64(1.0), 'paid_search': np.float64(1.0), 'display': np.float64(1.0)}
- Posterior ROAS-draw correlations:

             affiliates  paid_search  display
affiliates         1.00        -0.10    -0.06
paid_search       -0.10         1.00    -0.11
display           -0.06        -0.11     1.00

- Residual lag-1 autocorrelation: -0.03; residual vs spend correlation: {'affiliates': -0.03, 'paid_search': 0.06, 'display': -0.0}
- Confounding flag: **none**.

## Caveats
- Intervals are wide where spend is noisy; treat ROAS as a range, not a point.
- The move to two home-working days is a possible shift in behaviour not in the data; if it changed demand or spend timing, it is an omitted factor.
- Adstock window is capped at 8 weeks; later effects are excluded as requested.