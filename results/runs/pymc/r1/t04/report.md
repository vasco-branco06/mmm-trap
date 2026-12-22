# Channel ROAS – summary

**Method.** Bayesian marketing mix model on 104 weeks of revenue. Each channel has carry-over (geometric adstock, up to 8 weeks) and diminishing returns (saturation). Market `demand` is a control, because spend rises and falls with demand (correlation about 0.65) and demand also drives sales. ROAS follows your definition: modelled revenue minus revenue with that channel zeroed in every week, with other channels unchanged, divided by that channel's total spend. Only in-sample weeks count.

| Channel | ROAS (revenue per 1 spent) | 90% interval |
|---|---|---|
| online_video | 1.65 | 0.67 – 2.76 |
| display | 2.84 | 0.37 – 6.47 |
| paid_search | 2.15 | 0.48 – 4.10 |

**Reading it.**
- All three channels return more than they cost on average, but the intervals overlap heavily. The data does not support ranking them. Online video is the best determined; display is the most uncertain.
- Channels are separable. Their spend correlates at 0.56–0.70, and variance inflation factors are all below 2.5, so no channels are merged.
- Demand is the largest driver of revenue. Without the demand control, ROAS would be overstated.
- Confounding flag: none. After the model, residuals show no lasting step or drift. In particular nothing looks like a level shift that would suggest the showroom repaint and new signs (or another unseen factor) moved both spend and sales. We can't rule out an effect that is small or that the data can't show. If the repaint date is known, add it as a variable and re-check.

**Caveats.** These are observational estimates. Carry-over and saturation shapes are weakly identified (wide posteriors), which drives much of the interval width. Spend ranges seen in the data limit what we can say about much higher or lower budgets. Effects arriving after the last week are excluded, as requested, so ROAS is slightly understated for channels with carry-over.
