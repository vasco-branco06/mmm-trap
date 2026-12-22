# Marketing mix results

## Answer (ROAS = extra revenue per 1 spent, 90% interval)

| Channel | ROAS | 90% interval |
|---|---|---|
| paid_social | 0.85 | 0.34 – 1.69 |
| paid_search | 1.10 | 0.38 – 2.36 |
| influencers | 6.4 | 2.7 – 14.1 |

All three channels could be told apart. Paid social and paid search are the least certain: both are around break-even, and the interval allows a return below 1.

## The main finding: something unrecorded moved both spend and sales

A standard model (adstock, saturation, demand, trend, seasonality) gives much higher numbers: social about 1.9–2.6 and search about 4.1–5.3. I don't trust them, for these reasons:

- In about 20% of weeks, social and search spend jump together. Those weeks carry about 1,200 more revenue than the spend curves explain (t-stat 5–7). This holds even with very flexible spend-response shapes.
- Next week's search spend "predicts" this week's revenue (t of about 4). Spend can't cause sales in the past, so something else is driving both.
- This fits the price promotions that nobody dated. Spend was probably raised during promotions, and the promotions lifted sales by themselves. A model that ignores them gives the ad channels credit for the promotion lift.

I fitted a model that infers the unrecorded promotion weeks from spend and revenue together. It found about 34 promotion weeks, each adding roughly 1,500 revenue (90%: 1,300–1,730) and about 2.3× social and search spend. Influencer spend is not tied to these weeks, so its estimate barely depends on the adjustment. The table above pools the adjusted models (two saturation shapes, with and without a courier step).

## Caveats

- The promotion weeks are inferred, not observed. The adjustment depends on promotions showing up as joint spend bursts plus a sales lift. If you can recover the real promotion dates, add them as a control and I'd expect the social and search intervals to narrow.
- Influencer ROAS is high but very uncertain. Spend is small and the estimate moves with the saturation shape (median about 5.5–7.6).
- Courier change: no clear effect. The best-fitting level shift (about July 2025) was weak, and adding it moved ROAS very little. It can't be dated without the actual change date.
- ROAS counts only the weeks in the data, so carry-over after the last week is excluded, as requested.
- Checks: no divergences, R-hat ≤ 1.011, effective sample size > 600 on every fit.

Files: `model.py` (models), `eda.py`, `diag.py`, `robust.py` (diagnostics), `inference_*.nc` (posteriors), `model_summary.json`.
