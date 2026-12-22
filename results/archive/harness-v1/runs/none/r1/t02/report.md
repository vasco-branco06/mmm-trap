# Which channels pay their way?

## Answer

| Channel | ROAS (middle estimate) | 90% interval | What we can say |
|---|---|---|---|
| tv | 3.4 | 2.4 to 4.6 | Brings in more revenue than it costs. This is the firm result. |
| paid_search | 1.2 | 0.1 to 3.9 | Unclear: could lose most of the money or return several times it. |
| out_of_home | 1.5 | 0.2 to 3.6 | Unclear. |
| paid_social | 1.5 | 0.2 to 4.6 | Unclear. |

ROAS is revenue per unit of spend, not profit. A ROAS above 1 only pays its way if your margin covers it: at a 50% margin you need a ROAS above 2.

These are averages over all spend in the data. They do not tell you what the next unit of spend would return.

**For the board:** keep TV. Do not cut or expand the other three on this evidence alone. To settle them, run a planned test: change one channel's spend sharply in some regions or periods and compare with the rest.

## How we got there

- 156 weeks of data (2024 to 2026).
- A Bayesian regression of weekly revenue on your demand index and the four channels. Each channel's effect can carry over into later weeks and can flatten as spend rises.
- Each channel's effect is assumed to be zero or positive. This assumption matters for the three unclear channels. Unrestricted fits sometimes gave them negative values, so their lower ends should not be read as proof that they help at all.
- ROAS is calculated as you defined it, counting only weeks inside the data.

## How much the answer depends on modelling choices

Middle estimates from alternative versions of the model:

| Version | tv | paid_search | out_of_home | paid_social |
|---|---|---|---|---|
| Main model (reported above) | 3.4 | 1.2 | 1.5 | 1.5 |
| Effect may peak after the week of spend | 3.1 | 0.9 | 1.5 | 0.8 |
| No flattening with higher spend | 2.3 | 0.6 | 1.1 | 0.9 |
| Looser starting assumptions | 3.4 | 1.1 | 1.4 | 1.6 |
| Trend and season added | 3.5 | 1.4 | 1.8 | 1.4 |
| One lasting jump in sales at an unknown date | 3.1 | 1.5 | 2.1 | 1.6 |
| Demand from the two previous weeks added | 3.3 | 1.2 | 1.4 | 1.4 |

TV stays above 1 in every version. The reported intervals come from the main model and do not include the differences between versions. The version without flattening fits about as well as the main one and puts TV nearer 2.3, so treat 3.4 as possibly on the high side.

## Can the channels be told apart?

Yes. After allowing for demand, the spend on the four channels moves almost independently (correlations of 0.14 or less). The wide intervals come from weak signals relative to week-to-week noise, not from channels moving together.

## Missing factors and the booking app

We did not flag a missing factor. This is a judgement, and it cannot be proven from this data.

- Your demand index explains much of both spend and revenue, and the model accounts for it.
- In a check on a simpler model, future spend showed no clear link with current sales.
- The data does not say when the app went live. We searched for a lasting jump in sales or a change in how channels perform and found no convincing one. If you send us the launch date, it is worth testing directly.

## Caveats

- Some patterns remain unexplained. Very flexible models found effects stretching over many weeks, with erratic ups and downs. They predicted held-out weeks worse, so we did not use them.
- We assume your demand index is not itself driven by your advertising. If it is, these figures would miss that part of the effect.
