# Return on ad spend by channel

Based on 143 weeks, 1 January 2024 to 21 September 2026.

| Channel | ROAS (best estimate) | 90% interval | How much to trust it |
|---|---|---|---|
| paid_search | 4.0 | 1.9 to 6.0 | Above 1 under every model tried, but the size depends on the model |
| paid_social | 2.0 | 0.8 to 3.2 | Probably above 1, not certain |
| influencers | 2.6 | 0.3 to 8.6 | Very uncertain: this data does not tell us whether it pays back |

ROAS of 4.0 means about 4 in sales for each 1 spent, over these weeks. It is **sales, not profit**: compare it with your margin. At a 40% margin, for example, a channel needs a ROAS of 2.5 to break even. It is also the average over all spend, not the return on the next unit spent, so do not move budget on these figures alone.

## What we did

We modelled weekly sales from the three channels' spend, your demand index, a slow trend and the time of year. The model lets advertising carry over into later weeks and lets extra spend have less effect at high levels. To get each ROAS, we compared predicted sales with and without that channel.

## Why the intervals are wide

- **The shape of diminishing returns is not settled by the data.** We used two plausible shapes, which fit about equally well, and gave them equal weight:

  | Channel | S-shaped curve | Steadily flattening curve |
  |---|---|---|
  | paid_search | 2.9 (1.7 to 5.0) | 4.7 (3.5 to 6.3) |
  | paid_social | 1.4 (0.7 to 3.1) | 2.3 (1.5 to 3.3) |
  | influencers | 2.7 (0.3 to 8.6) | 2.7 (0.4 to 8.6) |

- **Influencer spend is small and varies little**, so its effect is hard to see against normal weekly swings in sales.
- Changing how we handle season and trend (tried with the S-shaped curve) moved the estimates much less than changing the curve.

The channels can be told apart. Paid social and paid search tend to rise together, but not so closely that their effects mix.

## Promotions and the courier change

With no dates for either, neither is in the model.

- We saw **no clear sign that something missing drove both spend and sales**, so the result is flagged `none`. This does not prove there was nothing. A promotion that always coincided with heavier advertising would be credited to the ads, and this data alone could not reveal it.
- One thing we noticed: weeks with unexpectedly high sales tend to be followed by higher paid search spend. The link is weak, and weaker still without the week of 30 December 2024. It could be chance, or budgets reacting to recent sales.
- We tried adding a single permanent jump in sales at various dates, as a courier change might cause. None improved the fit much, and paid search and paid social changed little. Influencers moved more (about 3.4 to 5.3 in the rough fits used for this check), another sign of how fragile that figure is.

## What would sharpen this

1. **Dates of the promotions** (from order or discount-code records) and of the courier change. This is the most useful thing to recover.
2. **A planned test**: pause or raise one channel for several weeks, or in some regions only. Start with influencers, where we know least.
3. A note of how budgets are set, especially whether search spend follows recent sales.

## Other assumptions

The demand index is taken to be unaffected by your advertising. The intervals reflect uncertainty within these models, not the chance that the models themselves are wrong.

Scripts: `diag.py` (checks), `bayes.py` (main model), `compare.py` (curve comparison and the combined intervals).
