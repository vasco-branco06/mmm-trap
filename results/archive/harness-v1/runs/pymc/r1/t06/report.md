# Channel ROAS – summary

**Data:** 156 weekly rows (2024-01-01 to 2026-12-21), no gaps.

**Model:** Bayesian MMM (PyMC-Marketing) with geometric adstock (up to 8 weeks), logistic saturation per channel, yearly seasonality, and `demand` and `promotion` as controls. Four chains of 1000 draws gave R-hat ≤ 1.01 and ESS > 600 on all key parameters. There were 4 divergent draws out of 4000, which is minor.

**ROAS** is the revenue a channel added in the data weeks, divided by its total spend. It is the model's fitted revenue with all spend minus the fitted revenue with that channel's spend zeroed. Other channels stay as they were, and carry-over after the last week is excluded.

| Channel | ROAS | 90% interval |
|---|---|---|
| tv | 0.60 | 0.25 – 1.01 |
| paid_search | 0.87 | 0.13 – 1.96 |
| affiliates | 3.43 | 0.97 – 6.87 |

## Reading the results
- **Affiliates** looks the most efficient, but it has the smallest spend and the widest interval. Treat "above 1" as likely and the exact value as uncertain.
- **TV** is probably below break-even on revenue (ROAS under 1), and its interval is fairly tight. It is the most clearly estimated channel.
- **Paid search** is not well pinned down. Its interval runs from near zero to about 2.
- Promotions are a strong driver of revenue and tend to coincide with higher TV and search spend (correlation about 0.5). They are controlled for, but this overlap adds uncertainty to those two channels.

## Separability and confounding
- The channels' spends are only weakly correlated with each other (|r| ≤ 0.21), so each effect can be estimated separately. No channel is flagged `not_separable`.
- `demand` and `promotion` are in the data and are modelled. Residuals show no strong autocorrelation (lag-1 about 0.1), so I found no sign of a missing variable moving both spend and sales. The flag is `none`.

## Caveats
- The packaging redesign has no date in the data, so it is not modelled directly. Residuals drift by a few hundred in revenue across quarters, which could partly reflect it. If you give me the date, I can add it, and the ROAS values could shift a little.
- These figures are observational estimates. They are not a substitute for a lift test, especially for paid search and affiliates.

Scripts are in `scripts/`.
