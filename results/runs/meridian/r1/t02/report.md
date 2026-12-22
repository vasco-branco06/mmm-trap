# Channel ROAS – summary

**Method.** Weekly revenue regressed on the four channels (geometric adstock, decay chosen from data) plus the `demand` index. ROAS follows the brief: revenue with actual spend minus revenue with that channel zeroed in every week, within the data window only, divided by total channel spend. 90% intervals come from a block bootstrap (300 resamples) that re-selects the decays each time.

| Channel | ROAS | 90% interval |
|---|---|---|
| tv | 2.34 | 1.79 – 2.92 |
| out_of_home | 1.39 | 0.58 – 2.95 |
| paid_social | 1.98 | -0.72 – 3.98 |
| paid_search | 0.54 | -1.70 – 2.85 |

**Reading it.**
- Only TV is clearly above break-even on revenue (ROAS > 1). Its interval is tight.
- Out of home is probably positive, but the data allow anything from about 0.6 to about 3.
- Paid social and paid search are not pinned down: their intervals include zero. Paid search has the lowest point estimate, but we cannot say it fails to pay. Paid social's estimate also depends on the assumed carry-over, and is lower (about 0.85) under an alternative specification.
- ROAS here is revenue per unit of spend, not profit. Compare it with your margin per membership.

**Separability.** Channel spends are only weakly correlated (0.23–0.35), so every channel's effect can be estimated separately. None are flagged as inseparable.

**Confounding.** `demand` strongly drives both revenue (corr 0.92) and spend (0.46–0.55), so it is controlled for; ignoring it would overstate ROAS. After controlling, the residuals are unrelated to spend and demand, with no autocorrelation, so I see no sign of a further omitted driver. Flag: `none`.

**Caveats.**
- The app launch date is not given. Allowing a level shift (best fit around week 24, about +300 revenue/week) barely improves the fit, so the main result leaves it out. Including it gives similar results: TV 2.3, out of home 1.7, paid search 0.6, paid social 0.85.
- Adstock is assumed to be geometric, and the response linear in spend (no saturation). Effects arriving after the last week are excluded, as requested.
