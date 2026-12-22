# What is the advertising doing? (ROAS by channel)

**Method.** Weekly revenue regressed on each channel's spend (with geometric carry-over, decay chosen per channel by grid search), the demand index, and a linear time trend. ROAS follows your definition: modelled sales with the channel at zero in every week, others unchanged, divided by that channel's total spend. Only in-sample weeks are counted. Intervals are 90% residual-bootstrap intervals (300 resamples, carry-over re-selected each time).

| Channel | ROAS | 90% interval |
|---|---|---|
| paid_search | 2.86 | 2.15 – 3.73 |
| tv | 1.43 | 0.47 – 1.97 |
| print | 1.03 | -0.86 – 3.57 |
| online_video | 0.05 | -0.62 – 1.09 |

**Reading it.**
- Paid search clearly pays back and is the best performer.
- TV is positive; it carries over strongly from week to week (decay about 0.8).
- Print's estimate is about break-even, but the interval is very wide. The data cannot say whether it is good or bad.
- Online video shows essentially no return. It is also the least certain to pin down. Without the trend term its ROAS rises to about 0.5, so treat it as "no clear evidence of return", not proof of zero.

**Separability.** Each channel's spend is only moderately predictable from the others and from demand (R² 0.38–0.57), so all four channels are estimable. None is flagged as inseparable. Wide print and online video intervals reflect noise, not exact overlap.

**Confounding.** Demand is in the data and is controlled for. Spend rises with demand (correlation about 0.55), which is why leaving it out would overstate every channel. After controlling for it, residuals are uncorrelated with every channel's spend and show no autocorrelation, so I see no sign of an omitted variable that moved both spend and sales (flag: none).

**Caveats.** Linear response (no saturation fitted), so ROAS is an average over observed spend levels. The help-desk tool change doesn't touch these data. The trend is mildly negative (t ≈ -2.2). Code is in `scripts/`.
