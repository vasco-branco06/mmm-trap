# ROAS summary

**Method:** weekly revenue regressed on each channel's spend (with a carry-over/adstock decay chosen per channel), plus the demand index and promotion depth as controls. ROAS = (modelled sales − sales with that channel set to zero in all weeks) / total channel spend, using in-sample weeks only. 90% intervals come from a block bootstrap, which also re-selects the decay each time.

| Channel | ROAS | 90% interval |
|---|---|---|
| tv | 0.29 | 0.07 – 0.63 |
| paid_search | 1.18 | 0.25 – 2.23 |
| affiliates | 3.41 | 1.54 – 5.62 |

**Findings**
- All three channels can be separated. Their spend is only weakly correlated (|r| ≤ 0.21), so none is flagged as not separable.
- Promotions are the biggest single driver (about +1,650 revenue per promo-depth unit), and tv and paid_search spend rise during promotions (r ≈ 0.47). Promotion is in the data and is controlled for. Without that control, tv and search would look better than they are.
- Affiliates look the most efficient. They also have the smallest spend, and the interval is wide.
- TV is the weakest and its range includes values near zero.

**Confounding:** flagged `none`. After controls, residuals are uncorrelated with every spend series and show no level shift or drift. That includes the packaging redesign, but its date isn't in the data, so a small effect can't be ruled out.

**Caveats**
- The model is linear in spend, with no saturation. Marginal returns at higher spend may be lower than these average ROAS figures.
- The intervals are wide. Treat the ranking (affiliates > paid_search > tv) as more reliable than the exact values.
