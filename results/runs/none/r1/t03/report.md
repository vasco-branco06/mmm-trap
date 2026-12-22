# Marketing mix: ROAS by channel

| Channel | ROAS | 90% interval |
|---|---|---|
| paid_social | 1.22 | 0.92 – 1.53 |
| paid_search | 2.31 | 1.91 – 2.73 |
| influencers | 2.39 | 0.85 – 3.82 |

ROAS is defined as in your brief: the in-sample sales difference when a channel's spend is set to zero in every week, divided by that channel's total spend.

## Method
- Weekly revenue is modelled as a baseline plus a trend, the demand index, a step change for the courier switch and a promotion indicator. Each channel gets a carry-over (adstock) term, and its effect is linear in that term.
- Both the courier change and the promotion weeks were unknown, so I inferred them from the data. The best-fitting courier change is around September 2025, but it is weakly identified. Promotion weeks were taken from runs of unusually high residual sales. This inference is rough and changed between iterations.
- Intervals come from a block bootstrap of the residuals, with the carry-over rates and the promotion and courier timing held fixed. They therefore understate the real uncertainty.

## Caveats
- **Channels are separable.** Social and search spend are correlated (0.55) but not collinear, and influencer spend is nearly independent of both. No channel is flagged as inseparable.
- **Suspected omitted variable.** The undated promotions look like a missing driver. Sales rise for runs of weeks, and several of those runs coincide with spend spikes (for example weeks 27–29 and 59–62). If promotions also pushed spend up, some promotion lift is being credited to ads. Paid social and paid search are the most exposed.
- **Estimates shift with the promotion definition.** Across iterations, paid_social moved between about 1.1 and 1.4, and paid_search between about 1.7 and 2.3. Influencers moved between about 1.4 and 2.6. Treat the ranking of search and influencers as uncertain. Social is the lowest in every version.
- **Wide influencer interval.** Influencer spend is small and varies little, so its estimate is the least precise.
- **Recommended fix.** Record the actual promotion dates and courier-change date and re-run the model with them.
