# ROAS by channel

Method: Bayesian regression of weekly revenue on demand plus each channel's spend, with carry-over (adstock, up to 8 weeks) and diminishing returns. ROAS = (modelled sales with the channel - modelled sales with that channel at zero in every week) / total channel spend, using only weeks in the data. The model converged (r-hat 1.00).

| Channel | ROAS | 90% interval |
|---|---|---|
| paid_social | 2.97 | 1.96 – 4.30 |
| paid_search | 1.15 | 0.22 – 2.19 |
| radio | 0.93 | 0.07 – 2.43 |

- **paid_social** is clearly the strongest; even the low end is above 1.
- **paid_search and radio** are uncertain. Their intervals reach down close to zero and overlap each other, so the data can't say which of the two is better or whether either pays back.
- Suggestion: shifting some budget toward paid_social is supported; don't make big cuts or increases between search and radio on this data alone.

## Checks
- **Separability:** channel spends are nearly uncorrelated (|r| ≤ 0.18), so each channel's effect can be separated. No inseparable groups.
- **Confounding:** demand is in the data and is included in the model, which matters because social and radio spend rise with demand (r≈0.33–0.35). After that, residuals show no pattern against spend, demand or time, and no leftover spikes, so I see no evidence of a missing driver (flag: none). The newspaper article about the founder isn't visible as an unexplained jump, but we have no date for it, and a small effect could be hidden in the noise.
- **Caveats:** 128 weeks is modest data; the adstock and saturation shapes are assumptions; effects after the last week are excluded, as requested.
