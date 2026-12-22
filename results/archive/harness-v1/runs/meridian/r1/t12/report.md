# ROAS by channel

ROAS = (revenue with the channel's spend zeroed in every week − actual revenue effect) / total channel spend, within the 130 weeks of data only.

| Channel | ROAS | 90% interval |
|---|---|---|
| out_of_home | 1.96 | 1.14 – 2.87 |
| paid_search | 1.16 | 0.70 – 1.64 |
| radio | 0.68 | −0.12 – 1.46 |
| paid_social | 0.52 | 0.24 – 0.81 |

## Method
Regression of weekly revenue on each channel's spend (with a short carry-over/adstock effect, decay about 0.3), demand, promotion strength, and a level shift from April 2025 (the best-fitting date for the logo change, which is a guess because the date is not in the data). Intervals come from a block bootstrap of the residuals (1,000 draws), including re-selection of the decay.

## Notes
- **Promotions matter.** Paid social and paid search spend rose during promotions (correlations of about 0.68 and 0.61 with promotion), and promotions lift revenue strongly. Without controlling for promotion, those two channels would look much better than they are. With the control, their ROAS is modest.
- **All four channels are separable.** Spend correlations between channels are low (the highest is paid_social/paid_search at 0.56), so no channel group is marked inseparable.
- **Radio is uncertain.** Its interval includes zero, so we can't say whether it pays back.
- **Logo change.** The estimated shift is small (about +110 revenue per week, about 1%) and doesn't change the channel results. I found no sign of a missing variable moving both spend and sales, so the flag is "none". This is a judgement from the diagnostics, not proof.
- **Model limits.** The model is linear in spend, with no diminishing returns. ROAS therefore describes average returns over the observed spend, not the return on extra spend. The intervals reflect sampling noise but not that assumption.
