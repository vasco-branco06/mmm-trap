# ROAS by channel

Method: weekly revenue regressed on each channel's adstocked spend (carryover decay chosen from the data), plus demand and promotion as controls. ROAS is the model's revenue with the channel on minus revenue with its spend set to zero, divided by total spend. Only weeks inside the data are counted. 90% intervals come from a block bootstrap.

| Channel | ROAS | 90% interval |
|---|---|---|
| paid_social | 0.63 | 0.33 – 0.97 |
| radio | 0.84 | -0.26 – 1.93 |
| out_of_home | 1.76 | 1.03 – 2.96 |
| paid_search | 1.18 | 0.68 – 1.74 |

- Paid social and paid search spend rise in promotion weeks (correlation about 0.6–0.7). Promotion is in the data and is controlled for. The channels are still separable, but their intervals are wider because of this overlap.
- Radio is too noisy to pin down. Its interval includes zero.
- Out of home looks strongest, but the interval is wide.
- The logo change has no date in the data. I looked for a step change in sales and found only weak evidence of one, so I did not flag omitted-variable confounding (`none`). A logo effect that coincided with spend changes could bias the numbers.
- The model is linear with simple carryover. I did not model saturation, so the figures are average returns at current spend levels.
