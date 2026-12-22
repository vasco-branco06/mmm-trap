# Return on ad spend, January 2024 to June 2026 (130 weeks)

| Channel | ROAS | 90% interval | Verdict |
|---|---|---|---|
| Paid search | n/a | n/a | Cannot be separated from paid social |
| Paid social | n/a | n/a | Cannot be separated from paid search |
| Radio | 0.48 | 0.05 to 2.05 | Estimated, but very uncertain |
| *Search and social together* | *1.97* | *1.25 to 3.79* | *Estimated as one block* |

ROAS here is extra sales per unit of spend. It is revenue, not profit.

## What this means for the budget

- **Search and social together bring in more sales than they cost.** Whether that is profitable depends on your margin. At a ROAS of 2, you need a gross margin of about 50% to break even.
- **Do not move money between search and social on the strength of this data.** You almost always raised and cut them together, at about 1.5 on social for every 1 on search (correlation 0.997). When both are modelled separately, the intervals are roughly 0.1 to 4.6 for search and 0.1 to 3.7 for social. That is too wide to rank them.
- **Radio is probably weak, but this is not settled.** The central estimate returns less in sales than it costs. The data still allow anything from almost nothing to about twice the spend.
- The combined figure describes the mix you actually ran. It says nothing about spending on only one of the two.

## How to get the missing answers

1. For 8 to 12 weeks, change search and social **independently**. For example, hold search steady while social goes up and down in alternate fortnights, then swap. A regional on/off test would be better still.
2. For radio, run clear on and off periods, or larger swings than usual.

A test of this length may still leave wide intervals, but it adds the kind of variation the history lacks.

## How we got there

A Bayesian marketing mix model (PyMC-Marketing) with your demand index as a control, carryover of ad effects from week to week, and diminishing returns.

- **Fit:** it explains about 89% of the week-to-week variation in revenue. In a test on the last 13 weeks, held back from the model, the average error was 3.1% (7.0% when just guessing the average).
- **Sampler checks:** the models converged (R-hat below 1.01). One variant had a single divergent sample.
- **The headline figures average two curve shapes** for diminishing returns (logistic and Hill). The data cannot choose between them, and they disagree:

| Model | Search + social | Radio |
|---|---|---|
| Logistic curve | 1.77 (1.22 to 2.63) | 0.38 (0.04 to 1.08) |
| Hill curve | 2.34 (1.30 to 4.32) | 0.63 (0.07 to 2.79) |
| Logistic, adding yearly seasonality | 1.74 (1.19 to 2.61) | 0.35 (0.03 to 1.07) |
| Logistic, adding a trend | 1.76 (1.20 to 2.60) | 0.38 (0.04 to 1.12) |
| Logistic, adding a step in April 2024 | 1.82 (1.26 to 2.62) | 0.33 (0.03 to 0.98) |
| Logistic, looser priors on ad effects | 1.75 (1.18 to 2.63) | 0.40 (0.04 to 1.11) |

A simple straight-line regression with carryover gives lower figures, about 1.3 for search and social and 0.3 for radio. Treat the exact level as less certain than any single row suggests. The result depends on assuming what sales would look like with no ads, and you never had a week with zero spend.

## The roastery move and other missing factors

The data do not record when you moved. We looked for a sudden shift in sales level, or in how sales respond to demand or ads, at each week (leaving out the first and last 12). None was convincing. The strongest candidate for a level shift was April 2024, and adding it barely changes the results.

We therefore found **no sign that something missing from the data drove both spend and sales**. This does not prove there is nothing. Please check:

- **Move date:** tell us when it was, especially if it was near the start or end of the period, or if supply was disrupted.
- **Other activity:** promotions, price changes, or shop events timed with advertising would bias these figures.
- **Demand index:** we assumed your ads do not influence it. If they do, the model may understate what the ads achieve.

## Files

- `result.json`: the figures in the requested format.
- `fit.py`: the models. `fits.json`: their full output.
- `checks.py`: the preliminary checks.
- `inference.nc`: the saved main (logistic) model. The headline figures also use the Hill fit, which `fit.py` recreates.
