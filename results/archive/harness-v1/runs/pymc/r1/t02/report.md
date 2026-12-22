# Which channels pay their way?

Based on 156 weeks, 2024-01-01 to 2026-12-21.

## Answer

| Channel | Total spend | ROAS | 90% interval | Chance ROAS > 1 | Verdict |
|---|---|---|---|---|---|
| tv | 70,056 | **3.0** | 1.9 – 5.0 | about 100% | Brings in more sales than it costs |
| paid_social | 27,480 | 1.3 | 0.2 – 6.3 | 60% | Unclear |
| out_of_home | 26,603 | 1.0 | 0.2 – 3.8 | 52% | Unclear |
| paid_search | 21,217 | 0.9 | 0.1 – 4.5 | 45% | Unclear |

ROAS here is extra sales per unit of spend, using your definition. It counts sales, not profit: a channel only pays for itself if ROAS is above 1 divided by your margin.

- **TV is the one clear result.** It stayed well above 1 in every model that controlled for demand.
- **The other three are not shown to work, and not shown to fail.** The data allows anything from almost no effect to several times the spend. Do not cut or scale them on these numbers alone.
- **To settle them, run an experiment.** For example, pause or raise one channel in some locations for several weeks and compare with the rest. A clearly planned change in spend over time is a weaker alternative if you cannot split by location.

## How we got there

A Bayesian marketing mix model (PyMC-Marketing) explains weekly sales using a baseline, your demand index, yearly seasonality, and each channel's spend. It allows for carry-over into later weeks and diminishing returns.

- **Demand matters a great deal.** You spend more when demand is high, and sales are higher then too. Without the demand index, the estimates rise to about 4–8, which would badly overstate the advertising.
- **Fit:** the main model explains about 92% of the week-to-week variation in sales. Its 90% predictive range covered 94% of weeks.
- **Holdout:** fitted without the last 26 weeks, it predicted them with an average error of about 2.6%, given the actual demand and spend. This checks the sales forecast, not the ROAS.
- **Sampling checks:** the main model had no divergences, R-hat of 1.007 or lower and effective sample sizes above 700.

## How much the choices matter

The data does not tell us the shape of diminishing returns. The table above therefore gives equal weight to two common shapes (logistic and Hill), and the ROAS is the median. Median ROAS under other choices:

| Model | tv | paid_search | out_of_home | paid_social |
|---|---|---|---|---|
| Logistic (main) | 3.1 | 0.8 | 1.1 | 1.0 |
| Hill | 3.0 | 1.1 | 1.0 | 1.6 |
| Looser priors | 2.9 | 1.1 | 1.3 | 1.5 |
| With a time trend | 3.4 | 0.8 | 1.0 | 1.0 |
| Baseline free to drift | 3.0 | 0.8 | 1.1 | 1.0 |
| Multiplicative effects | 3.0 | 0.9 | 0.9 | 1.2 |
| Without demand (not credible) | 3.9 | 4.2 | 4.6 | 7.5 |

Some checks were weaker than for the main model. The Hill fits had a few divergences (5–6 of 4,000 draws) and a lowest effective sample size of 320–350, below the usual 400. The drifting-baseline fit had 2 divergences and a lowest of 150. Treat the far ends of the wide intervals as rough. The upper ends also depend on the starting assumptions (priors).

## Can the channels be told apart?

Yes. Once demand is accounted for, their spend moves almost independently, and their estimates are only weakly linked. The wide intervals come from small effects relative to weekly noise, not from channels overlapping. All four are therefore marked `estimated`.

## Is something missing from the data?

We found no clear sign of it, so the flag is `none`. This is not proof: a hidden factor can bias the results without leaving a visible trace.

- **The booking app.** The data does not say when it launched. We searched for a lasting jump in sales at an unknown date and found no convincing one. Letting the baseline drift also barely changed the results. We did not test whether the app changed how well each channel works. Please send us the launch date so we can test both directly.
- **The demand index.** We assumed your advertising does not move it. If it does (for example, TV raising market interest), TV and the other channels may be undervalued.
- **Other factors** such as prices, promotions, openings or competitor activity are not in the data. If any of these changed along with spend, please share them.

## Files

- `result.json`: the numbers in the requested format.
- `mmm_run.py`, then `finalize.py`: reproduce the models and `result.json`. `explore.py` holds the first checks, including the search for a jump in sales.
- `inference.nc`: the saved main model.
