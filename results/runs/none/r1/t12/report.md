# ROAS report

**Method:** weekly revenue regressed on the four channels (geometric adstock carryover, alpha chosen by fit), plus demand, promotion and a linear trend. ROAS = (fitted revenue − fitted revenue with that channel zeroed) / total channel spend, within the data window only. 90% intervals come from a block bootstrap of residuals (adstock rates held fixed, so they are somewhat optimistic).

| Channel | ROAS | 90% interval |
|---|---|---|
| paid_social | 0.57 | 0.27 – 0.88 |
| radio | 0.83 | 0.02 – 1.60 |
| out_of_home | 1.75 | 0.99 – 2.50 |
| paid_search | 1.18 | 0.72 – 1.64 |

**Notes**
- Paid social and paid search spend rise in promotion weeks (correlation ~0.6–0.7 with promotion). Promotion is in the data and is controlled for. After that, social and search correlate only ~0.56, so they remain separable. No channels were flagged as inseparable.
- Radio is the least certain, and its interval nearly reaches zero.
- The logo change has no date and isn't in the data. I scanned for a level shift in the residuals and found none (residuals look uncorrelated, and a step at any date improves fit by at most ~2%). So I did not flag an omitted variable. This is weak evidence, because the date is unknown.
- Effects are assumed linear (no saturation), so ROAS is an average over the observed spend range.
