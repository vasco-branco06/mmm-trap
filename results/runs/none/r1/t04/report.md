# Marketing mix: ROAS by channel

**Method.** Weekly revenue regressed on the spend of the three channels plus the demand index (104 weeks). The effect is treated as linear and immediate. The residuals show no autocorrelation, no trend and no drift over time. Residuals also show almost no link to last week's spend. ROAS is the spend coefficient, which equals the "set this channel to zero" definition under a linear model. Intervals are 90%.

| Channel | ROAS | 90% interval |
|---|---|---|
| online_video | 1.16 | 0.70 – 1.62 |
| display | 1.14 | 0.28 – 2.00 |
| paid_search | 0.61 | 0.16 – 1.06 |

**Points to know**
- **Demand matters.** Spend rises when market demand is high. Without the demand control, ROAS would be overstated by about 2x (video 2.5, display 3.6, search 1.4). All three channels are estimated.
- **Channels are separable.** Spend correlations are moderate (0.56–0.70), so no channels are lumped together. Display is the least certain, because its spend is small and varies little, so its interval is wide.
- **Ranking.** Video and display look better than paid search. Search's interval sits mostly below 1, though the intervals overlap, so the ranking is not firm.
- **Confounding.** I found no sign of an omitted variable. The residuals are stable and unrelated to spend. The showroom repaint and new signs are not in the data. I cannot rule them out, but nothing in the data suggests they drove spend and sales together. Flag: `none`.
- **Limits.** The linear model ignores diminishing returns and carry-over beyond the week. Results apply to spend levels seen in the data.
