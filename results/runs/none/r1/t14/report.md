# ROAS by channel

Model: weekly revenue regressed on geometrically adstocked spend (carry-over chosen by fit, 0.3 for print and paid_social, 0 for radio), the demand index and an intercept. ROAS is computed as you defined it, over the weeks in the data only. Intervals are 90% from a block bootstrap.

| Channel | ROAS | 90% interval |
|---|---|---|
| print | 2.2 | 1.2–3.4 |
| radio | 1.1 | 0.6–2.4 |
| paid_social | 3.1 | 2.0–4.2 |

- All three channels can be separated. Their spend is only weakly correlated (radio and paid_social at 0.48 is the highest pair).
- **Confounding flag: suspected_omitted_variable.** January–mid-February 2024 has unusually high revenue and the heaviest radio spend of the whole period. Revenue then dropped sharply. That looks like the author evening and/or undated price promotions, which the data doesn't record. Adding a dummy for that block cuts radio ROAS from about 1.9 to 1.1 and barely moves print or paid_social. The radio interval is widened to cover both values. Treat radio as the least reliable number.
- The early-block dummy is my guess at where the event sat. The promo dates are unknown, so other promo weeks may still be inflating the results. If you can recover the promo and event dates, a rerun would tighten this.
- The model is linear, with no saturation curve, so ROAS is an average over the observed spend range. It does not tell you what the next pound will return.
