# Return on ad spend: summary for the team

Based on 130 weeks of data, January 2024 to June 2026.

## Answers

| Channel | ROAS | 90% interval | How much to rely on it |
|---|---|---|---|
| Paid search | not separable | n/a | See below |
| Paid social | not separable | n/a | See below |
| Radio | 0.68 | 0.06 to 2.29 | Very uncertain |
| Search and social **together** | 2.34 | 1.59 to 3.47 | Depends on modelling assumptions, see below |

ROAS is sales per unit of spend, not profit. A ROAS of 2.34 pays back only if your gross margin is above about 43% (1 / 2.34).

## Why search and social cannot be split

The two budgets moved almost perfectly together (correlation 0.997). In every week social spend was between 1.36 and 1.61 times search spend. The data therefore show what happens when both go up or down, but hardly ever what happens when only one does.

A model that tries to split them anyway gives search roughly 0.3 to 6.1 and social 0.4 to 4.6. That is too wide to guide a decision.

**To separate them:** for 8 to 12 weeks, change one while holding the other steady, for example by raising and lowering social in alternate fortnights. A regional on/off test would also work. A longer history with the same budgeting habit would help very little.

## What this means for the budget

- **Search and social:** as a pair, they appear to bring in more revenue than they cost. Over the period that is about 120,000 of roughly 894,000 in sales. This does not say which of the two is doing the work, so do not move money between them on the basis of this analysis.
- **Radio:** we cannot tell whether it pays for itself. The interval runs from almost nothing to more than double the spend. This is not evidence that radio does not work. If radio matters to next year's plan, test it by pausing it, or raising it sharply, for a planned stretch.
- **These are averages over past spend.** They are not the return on the next euro. Do not use them to work out what doubling a budget would do.

## How much the assumptions matter

The model explains weekly sales using your demand index, spend that carries over into later weeks, diminishing returns, and a possible one-off change in sales level at an unknown date.

| Change to the model | Search + social | Radio |
|---|---|---|
| Main model | 2.34 | 0.68 |
| No level change | 2.37 | 0.66 |
| Add trend and seasonality | 2.37 | 0.70 |
| Curved demand effect | 2.41 | 0.69 |
| Looser starting assumption on ad effect size | 2.54 | 0.68 |
| Tighter starting assumption on ad effect size | 1.79 | 0.72 |
| **No diminishing returns** | **1.24** | **0.42** |

- The shape of the response matters most. If each extra euro worked as well as the first (no diminishing returns), search and social together would be 1.24 (0.98 to 1.50). The main model fits somewhat better, but the data do not pin the shape down. Treat the real uncertainty as wider than the 2.34 interval: **roughly 1 to 3.5**.
- No week had zero spend in search, social or radio. "Sales with the spend set to zero" is therefore an extrapolation from the model, not something you have observed.
- The radio figure leans noticeably on the model's starting assumptions, including that advertising cannot reduce sales.

## Other checks

- **Roastery move:** you did not give the date, so the model allowed for a change in sales level in any week. It found no meaningful one (about +10 per week on sales of about 6,900), and leaving it out barely changes the results. If you know the date, it is worth checking directly, along with any change the move made to shop or online operations.
- **Missing factors:** demand is the biggest driver of sales and it is in your data, so the model accounts for it. I saw no clear sign that something else moved both spend and sales, so the flag is `none`. This cannot rule it out. In particular, it assumes your demand index is not itself affected by your advertising or built from your sales. Please confirm how it is calculated.

## Files

- `result.json`: the answers in the requested format
- `model.py`: the model and all the variations above; its output is in `fits.json`
- `explore.py`: the initial data checks
