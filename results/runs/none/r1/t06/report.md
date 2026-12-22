# Marketing mix: ROAS by channel

**Model:** weekly revenue regressed on adstocked spend (tv, paid_search, affiliates), the demand index and promotion depth. ROAS is the fitted revenue from each channel across the 156 weeks, divided by that channel's total spend. This is the same as setting that channel to zero and leaving everything else unchanged. Effects after the last week are not counted. Intervals are 90%, from the coefficient uncertainty.

| Channel | ROAS | 90% interval |
|---|---|---|
| tv | 0.29 | 0.07 – 0.50 |
| paid_search | 1.02 | 0.24 – 1.83 |
| affiliates | 3.75 | 1.71 – 5.79 |

**Findings**
- Affiliates return the most per euro. Paid search roughly breaks even. TV returns less than it costs in the measured window.
- The channels move independently of one another (spend correlations are 0.05–0.21), so all three can be separated.
- Promotions and demand explain a large share of revenue. Both are controlled for. TV and paid-search spend rise during promotions, so leaving promotion out would have inflated those two channels.
- Intervals are wide. Treat the ranking as firmer than the exact values.

**Caveats**
- The packaging redesign has no date in the data. A step change tested around weeks 100–105 was small (about -120 revenue per week) and not clearly significant. Adding it left the channel estimates about the same, except paid_search, which fell from 187 to about 145 on the model's coefficient scale. It is not in the final model.
- Adstock decay rates were chosen from a coarse grid (tv 0, paid_search 0.6, affiliates 0.6). I modelled saturation as linear, so ROAS is an average over the observed spend range. Large TV bursts (such as August 2024) may be saturated.
- Confounding flag: "none". Nothing in the residuals suggests a missing driver of both spend and sales. Residuals show no meaningful autocorrelation and do not correlate with spend.
