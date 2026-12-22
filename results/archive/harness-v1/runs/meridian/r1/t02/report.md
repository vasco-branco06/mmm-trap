# Which channels pay their way?

## Answer

| Channel | ROAS (best estimate) | 90% interval | What we can say |
|---|---|---|---|
| TV | 4.3 | 3.3 – 5.8 | Clearly brings in more revenue than it costs. The exact size is less certain than the interval suggests (see below). |
| Out of home | 1.3 | 0.4 – 3.9 | Not settled. |
| Paid search | 1.2 | 0.3 – 3.5 | Not settled. |
| Paid social | 1.2 | 0.3 – 3.1 | Not settled. |

ROAS is revenue per unit of spend, as you defined it. It is not profit. A channel pays its way only if ROAS is above 1 divided by your contribution margin. At a 50% margin, for example, it needs to be above 2.

**For the board:** TV pays its way if your margin is above roughly 30–40% (the higher figure allows for the lower TV estimates described below). For the other three, the data cannot say whether they do. That is not evidence that they don't work.

## How much to trust this

**The three smaller channels lean heavily on the model's starting assumption.** Before seeing data, the model assumed a ROAS of about 1.2 for every channel (90% range about 0.3 to 5). For these three the best estimates stayed near 1.2–1.3. The data mostly narrowed the upper end. A higher or lower starting assumption moves their estimates between about 0.8 and 1.5.

A separate regression with no starting assumption agrees they are unclear:
- Paid search and paid social have intervals that include zero.
- Out of home is around 0.8–1.6, and its interval includes zero in one of the four versions.

**They are still marked "estimated".** Their spend does not move closely enough with other channels to make them inseparable. The problem is that their effects are small next to the weekly noise.

**TV is robustly positive, but its size depends on an assumption.** It depends on how quickly extra spend stops paying off, which your data cannot pin down.
- Across the Meridian variants it stayed at about 4.2–5.0.
- Simpler regressions that assume little or no diminishing returns put it at about 1.4–3, mostly 2.3–3.
- Assuming strong diminishing returns pushes it above 6.

Treat "well above 1" as solid and "4.3" as approximate.

## What we checked

| Variant | TV | Paid search | Out of home | Paid social |
|---|---|---|---|---|
| Main model | 4.3 | 1.2 | 1.3 | 1.2 |
| More flexible baseline over time | 4.2 | 1.2 | 1.7 | 1.0 |
| Higher, wider starting assumption | 4.4 | 1.3 | 1.5 | 1.3 |
| Lower starting assumption | 4.2 | 0.8 | 0.9 | 0.8 |
| Allowing a jump in sales | 4.2 | 1.3 | 1.4 | 1.2 |
| Without the demand index (flexible baseline) | 5.0 | 2.0 | 1.8 | 2.6 |

- **Fit:** the main model explains 91% of weekly revenue variation, with a typical error of 2.3%. The sampling converged (R-hat at most about 1.02 in all variants).
- **The booking app:** we were not told the launch date, and found no convincing jump in revenue that the rest of the model could not explain. The best candidate was in late February 2024. It was weak, was picked after searching many dates, and barely changed TV. If you send us the date, we can test it directly.
- **Missing causes:** we flag `"none"`. Spending rises when demand is high, and we account for that using your demand index. We saw no clear sign of another hidden driver, but data like this cannot rule one out.

## Assumptions to confirm

1. **Your demand index is not itself driven by your advertising.** It moves closely with same-week spend. We assumed this is because budgets follow demand. If instead ads raise the index (for example, if it is built from searches for your brand), the figures above are probably too low.
2. **Spend and revenue are in the same currency and complete.** Revenue is weekly sales, so membership income from later months, or after the last week, is not credited to an ad unless it shows up in the data within the model's 8-week carry-over window.
3. **Unusual spend weeks are real.** The data checks flagged outliers, so please confirm that the large TV and paid search weeks are not entry errors.

## To settle the other three

Run a planned test: switch one channel off, or double it, in some regions or for several weeks, and compare. More weeks of normal spending are unlikely to resolve it quickly.

## Technical notes

- **Model:** Google Meridian, national weekly data (156 weeks), revenue as the outcome, demand as a control, constant baseline, carry-over up to 8 weeks, ROI prior LogNormal(0.2, 0.9).
- **Sampling:** 4 chains, 2000 adaptation, 1000 burn-in and 1000 kept draws each.
- **Reported values:** posterior medians with 5th–95th percentiles.
- **Defaults chosen without sign-off:** the modelling workflow normally asks for approval of paths, column mapping, settings and execution. No questions could be asked, so the defaults above were used.
- **Model not saved:** the Python environment lacks Meridian's `schema` extra, so there is no `.binpb` file. Rerunning `python model_build/fit.py main` from this folder refits the model.
- **Files:**
  - `model_build/fit.py`: the model and its variants (`knots`, `wide_prior`, `low_prior`, `step`, `no_demand`)
  - `model_build/roi_*.json`: results for each variant
  - `model_build/eda.html`: data checks
  - `diag.py`, `check.py`, `profile_tv.py`: the regression cross-checks
