# ROAS by channel

Model: weekly revenue = baseline + demand index + each channel's spend with carry-over (geometric adstock, up to 8 weeks), fitted as a Bayesian regression. ROAS follows your definition: the in-sample revenue change from zeroing one channel's spend in every week, divided by that channel's total spend. Carry-over past the last week is excluded.

| Channel | ROAS | 90% interval |
|---|---|---|
| affiliates | 0.63 | 0.06 – 1.53 |
| paid_search | 1.42 | 0.84 – 2.20 |
| display | 3.55 | 1.97 – 5.15 |

- All three channels are separable: spends are only weakly correlated (|r| ≤ 0.18), so none is flagged `not_separable`.
- Affiliates is the least certain. Its interval is wide and runs close to zero, so the data can't rule out very low return. It is probably below 1.
- Display looks strongest, and paid search is in the middle.
- Confounding flag: `none`. Demand is in the data and is controlled for. Residuals show no trend, no month pattern and almost no autocorrelation, and they are uncorrelated with spend. Nothing suggests a missing driver. The work-from-home change leaves no visible mark in this data.
- Caveat: the shape of the carry-over and saturation is assumed (linear response, geometric decay). The intervals reflect statistical uncertainty under that model only.
