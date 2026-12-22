# Media mix: ROAS by channel

**Method:** regression of weekly revenue on geometric-adstocked spend plus the demand index. Intervals come from a block bootstrap of the residuals (90%). I did not fit a full Bayesian MMM.

## Results
- **paid_search: ROAS about 3.6 (90% interval 2.8–4.4).** Its spend varies independently of the other channels, so it can be measured. Its effect is short-lived (adstock about 0.1), so little of it falls after the last week.
- **tv and out_of_home: not separable.** Out-of-home spend is about 0.45 × TV spend every week (correlation 0.997, ratio range 0.41–0.49). They always move together, so the data cannot say which one drives sales. A model that includes both gives very wide, unstable estimates: the TV coefficient is -0.2 ± 2.2. Their combined effect is positive, but I give no ROAS for either one. To separate them, run a test in which one channel's spend changes while the other's does not, such as a geo holdout or an OOH pause.

## Confounding
- Demand explains most of the variation in revenue (correlation 0.94) and is in the model. TV spend also tracks demand (correlation 0.55), so leaving demand out would overstate TV.
- After adjusting for demand, the residuals show no strong sign of a missing driver. Quarterly residual averages are mostly within noise, with a few moderate swings of about ±300 on a revenue of about 16,000. The residuals have almost no correlation with spend (0.12 for TV, 0.00 for paid search).
- The changed shop opening hours are not in the data. I saw no clear sign they moved both spend and sales, so I flagged "none". Treat that as "no evidence", not as proof. If you can supply the opening-hours dates, we can check this directly.

## Caveats
- This is observational data, and the ROAS is a linear approximation with no saturation.
- The paid_search interval reflects sampling noise only, not model-choice uncertainty.
