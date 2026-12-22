# ROAS by channel

**Method.** Weekly revenue was modelled with adstock (carry-over) and diminishing returns (saturation) per channel. Controls: the demand index, a linear trend and annual seasonality. The fit explains about 78% of revenue variance. ROAS follows your definition: fitted sales minus fitted sales with that channel set to zero in all weeks, divided by that channel's total spend. Only weeks in the data count. The 90% intervals come from a block bootstrap of the residuals, which is approximate.

| Channel | ROAS | 90% interval |
|---|---|---|
| paid_search | 5.75 | 3.9 to 9.2 |
| paid_social | 1.78 | 1.3 to 4.5 |
| influencers | 9.76 | -1.2 to 73 |

- **paid_search and paid_social** are clearly separable. Their spend is only moderately correlated (0.55), and their bootstrap estimates are uncorrelated. Search returns more per unit of spend than social.
- **influencers** is a weak result. Weekly spend barely varies (roughly 45 to 270), so the data cannot pin down where returns saturate. The point estimate is high, but the interval runs from slightly negative to very large. Treat it as "probably positive, size unknown", and do not use it for budget decisions without a test, such as a planned spend change or geo test. The channel is not mixed up with the others, because its spend is uncorrelated with theirs. The problem is a weak signal, not confusion with another channel.
- **Confounding: none suspected.** The unrecorded promotions and the courier change were considered. Social and search spend spikes together in bursts, for example May 2024 and Feb 2025, which is what promo-driven spending would look like. After the model, though, residuals in those burst weeks were not significantly different from other weeks. Residuals also show no lasting level shift that would suggest a courier effect, and are only weakly autocorrelated (0.12). The check has limited power, so a promo effect of a few hundred in revenue per week could still be hidden. If promo dates can be recovered, adding them to the model would settle it.
- Social ROAS in particular could be overstated if promos coincided with its spend bursts.
