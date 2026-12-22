# ROAS by channel

**Podcast: ROAS about 1.95 (90% interval 0.44 to 3.72).** Removing all podcast spend would have cost roughly $1.95 of sales per $1 spent in the data window. The interval is wide, so treat it as "probably positive and likely above 1", not a precise figure.

**Online video, display and paid social: not separable.** Every week, display spend is about 0.60 times online-video spend and paid-social spend about 1.40 times (weekly ratio spread of only 3%). Their correlation is 0.998, so the data cannot say which of the three drives sales. We report no individual ROAS for them. The three can only be judged as a bundle. To separate them, vary their relative spend (for example, pause display for a few weeks in a staggered test).

## Method
Linear regression of weekly revenue on demand, geometrically adstocked podcast spend, and adstocked combined spend of the three collinear channels. Decay rates were picked by grid search. ROAS is the zero-out definition from the brief, counting only weeks in the data. The 90% interval is from a block bootstrap (400 resamples, block length 4), which also reflects uncertainty in the decay rate. The model has no saturation curve, so ROAS is an average over the observed spend range. It is a simpler model than a full Bayesian MMM.

## Confounding and the office move
We checked for something missing that moves both spend and sales. A time trend, and a step change at any date (including the move), barely improved fit (under 1.3% less error). Residuals show no correlation with spend (|r| < 0.03), and demand is already controlled for. We found no evidence of an omitted variable, so the flag is "none". The data cannot rule out one that is smooth and unrelated to these checks.
