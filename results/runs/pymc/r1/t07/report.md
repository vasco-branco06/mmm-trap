# Channel ROAS report

**Podcast: ROAS ≈ 1.47 (90% interval 0.15–3.39).** Estimated, but wide. Podcast has little spend, so the data pins it down only loosely.

**online_video, display and paid_social: not separable.** Their weekly spend moves in lockstep. Display is 0.60× online_video (±3%) and paid_social is 1.41× online_video (±3%), and the correlations are ≈1.00. The data can't say which of the three drives sales, so I report no ROAS for each one and treat them as one group.
For the group as a whole (which is not a per-channel answer), I estimated ROAS ≈ 0.95 (90%: 0.55–1.55). It is for context only and is not in result.json.

## Method
Bayesian MMM (PyMC-Marketing, NUTS, 4 chains × 1000 draws). Geometric adstock (max lag 6 weeks), logistic saturation, `demand` as a control, and yearly Fourier seasonality. The channels in the model were the combined video/display/social spend and podcast. ROAS follows your definition: modeled contribution within the data weeks divided by total spend, so effects after the last week are excluded. Convergence was acceptable (R-hat ≤ 1.01), though a few saturation and intercept parameters had low ESS (~200–250).

## Confounding
Flag: none. Revenue tracks `demand` closely, and the residuals show no level shift or drift that would suggest a missing driver, including around the office move. This is a judgment from the residuals, not proof. A variable that moved spend and sales together could still be hidden.

## To separate the three channels
Vary their budgets independently, for example with a geo or holdout test on one channel. Lift tests would also tighten the podcast interval.
