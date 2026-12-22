# ROAS by channel

Model: weekly revenue = baseline + demand effect + adstocked spend of each channel (carry-over up to 8 weeks, decay estimated per channel). I fitted it as a Bayesian model in PyMC. ROAS follows your definition: revenue with all spend minus revenue with that channel zeroed, divided by that channel's spend, counting only weeks in the data.

| Channel | ROAS | 90% interval |
|---|---|---|
| online_video | 1.32 | 0.78 – 1.86 |
| display | 0.98 | 0.20 – 1.99 |
| paid_search | 0.59 | 0.12 – 1.09 |

- All three channels can be separated. Their spend is correlated (0.56–0.70) but not enough to merge them. The intervals are wide for display and paid_search.
- Online video has the highest estimated ROAS and the tightest interval. Paid search is the weakest. The display and paid_search intervals overlap a lot, so don't over-read the ranking between them.
- Demand is a strong driver of revenue, and spend rises with demand. I controlled for it, so the ROAS figures are not inflated by demand.
- Confounding flag: "none". After the model, the residuals show no autocorrelation and no relationship with spend. The showroom repaint and new signs are not in the data, so I can't rule out an effect. Nothing in the data points to one.
- Caveat: the model assumes a linear response (no saturation), so the ROAS figures are averages over the observed spend range. They are not guarantees for much larger budgets.
