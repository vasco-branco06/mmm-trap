# Return on ad spend, January 2024 to September 2026 (143 weeks)

| Channel | ROAS (mean) | 90% interval | How much to trust it |
|---|---|---|---|
| paid_search | 5.4 | 3.6 to 7.7 | Probably high in the ranking, but the number may be too high |
| paid_social | 3.1 | 1.9 to 4.7 | Moderate |
| influencers | 2.5 | 0.7 to 5.6 | Low: the range is very wide |

ROAS is sales per unit of spend, comparing actual sales with sales had that channel spent nothing in any week. These are sales, not profit. The intervals reflect uncertainty within the model. They do not cover the possibility that the model is wrong.

## Warning: something missing from the data seems to affect the results

**Sales that are unexplained in one week tend to be followed by higher paid_search spend the next week.** Next week's ads cannot cause this week's sales, so something else links them. This pattern is clear for paid_search and not for the other two channels.

Possible explanations:

- **Price promotions** lasting more than a week, lifting sales while search spend rose with them.
- **Budgets that react to sales**, for example raising search spend after a good week. On its own this would distort the estimates less.

The data cannot tell us which. We have flagged a suspected omitted variable as a judgement, not a proven fact.

The headline figures include a partial correction: the model also uses next week's search spend and last week's sales as stand-ins for the missing factor. This moved paid_search from about 6.4 to 5.4. The stand-ins are imperfect, so some bias may remain.

## How much the answer depends on modelling choices

| Version | paid_social | paid_search | influencers |
|---|---|---|---|
| Headline (with stand-ins) | 3.1 | 5.4 | 2.5 |
| No stand-ins | 3.4 | 6.5 | 3.1 |
| No stand-ins, more cautious starting assumption about ROAS | 3.2 | 6.5 | 1.9 |
| No stand-ins, more flexible long-term trend | 2.8 | 5.9 | 2.4 |

Simpler regression checks gave lower figures in places (paid_social as low as 1.7, paid_search 3.7) and influencers as high as 5.3. Treat the exact numbers as less certain than the intervals suggest.

The channels could be separated from each other: paid_social and paid_search often rise together, but not so closely that their effects cannot be told apart.

## Courier change

We do not know the date, and the data showed no step in sales that we could confidently attribute to it. The model does not include it separately.

## What would improve this

1. **Recover the promotion dates** from order history, discount codes or emails. This is the most useful step.
2. **Ask how search budgets are set**, and whether they follow recent sales.
3. **Find the courier change date.**
4. **Run an experiment** before moving a large amount of budget, for example by pausing or raising paid_search in some regions. Test influencers too, since its range is so wide.

ROAS here is an average over past spend. It does not tell you what the next unit of spend would return.

## Method and files

The model is Google Meridian (weekly, national), with `demand` as a control, carry-over and diminishing returns for each channel. The sampler converged (largest R-hat about 1.01). The model explains about 80% of the week-to-week variation in sales.

- `model_build/fit.py`: main model and variants (results in `variants.json`)
- `model_build/sens.py`: headline model with stand-ins (results in `sensitivity.json`, under the key `main`)
- `model_build/eda.html`: automated data checks, generated but not reviewed for this report
- `diag.py`, `diag3.py`: regression checks, including the next-week spend test. `explore.py`, `diag2.py`: supporting exploration

Run scripts from this folder. The fitted model was not saved, because the add-on Meridian needs for saving is not installed. The modelling guide we followed asks for approval at several steps; no one could be asked, so default choices were used.
