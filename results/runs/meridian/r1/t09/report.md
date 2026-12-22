# Channel ROAS – summary

**Method:** weekly revenue regressed on each channel's spend (with a short carry-over/adstock effect), the demand index, a trend and yearly seasonality. ROAS = (revenue with the channel − revenue with its spend set to zero) ÷ total channel spend, counting only weeks in the data. Intervals are 90% block-bootstrap intervals.

| Channel | ROAS | 90% interval |
|---|---|---|
| influencers | 2.5 | 1.9 – 3.0 |
| paid_social | 1.6 | 1.2 – 2.1 |
| online_video | 1.7 | 0.2 – 3.3 |
| email | 8.6 | 4.9 – 12.3 |

All four channels can be told apart: their spend is not collinear, so none is flagged "not_separable".

**Caution – likely omitted variable (flagged `suspected_omitted_variable`).** You mentioned unlogged price promotions. Several large spend spikes (e.g. late Mar/Apr 2024, Jun–Jul 2024, May 2025, Oct 2025) coincide with revenue peaks. Even after removing demand, trend and seasonality, spend in influencers, paid_social and email still moves together week to week. That pattern suggests a hidden driver, probably promotions, that raised both spend and sales. If so, the ROAS figures above are probably **overstated**. This is most likely for email, whose spend is small and rises in the same weeks as the promotions, so treat the email figure of about 8.6 as an upper bound. The intervals reflect statistical noise only, not this bias. Logging promotion dates would let us correct for it.
