# ROAS by channel

**Method.** Weekly revenue was regressed on each channel's adstocked spend (carry-over fitted per channel), the demand index, a linear trend and yearly seasonality. ROAS follows your definition: fitted revenue with actual spend minus fitted revenue with that channel's spend set to zero in all weeks, divided by that channel's total spend. Only weeks in the data count. Intervals are 90% block-bootstrap intervals.

| Channel | ROAS | 90% interval |
|---|---|---|
| print | 2.23 | 1.27 – 3.19 |
| radio | 2.38 | 1.76 – 2.89 |
| paid_social | 1.93 | 1.12 – 2.74 |

**Separability.** All three channels can be told apart. Print is nearly uncorrelated with the others. Radio and paid_social are moderately correlated (about 0.5), which widens their intervals but does not stop the model separating them. The intervals overlap heavily, so the data cannot rank the channels with confidence.

**Confounding flag: suspected_omitted_variable.** The unrecorded price promotions and the author evening are likely to have raised sales and probably spend in the same weeks. Several of the biggest revenue spikes line up with spend spikes that demand does not explain (for example 2025-06-30 and 2026-07-06). A variable that is missing from the data would be credited to the ad channels, so these ROAS figures are probably biased upward. Treat them as upper-leaning estimates. Recording promotion and event dates would fix this.

**Caveats.** The model is a simple linear adstock model with no saturation curve. The intervals reflect sampling noise only, not the omitted-variable bias.
