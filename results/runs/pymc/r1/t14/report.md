# Marketing mix: ROAS by channel

**Method.** Bayesian MMM (PyMC, 4 chains x 1000 draws; R-hat <= 1.01, ESS > 800, no divergences) on 104 weeks of revenue. Each channel has carry-over (adstock, short, ~0.2-0.3 weekly decay) and diminishing returns. Controls: the demand index, a linear trend and yearly seasonality. ROAS is computed as you defined it: revenue with all spend minus revenue with that channel's spend zeroed in every week, divided by that channel's total spend, counting only weeks in the data.

| Channel | ROAS (median) | 90% interval |
|---|---|---|
| print | 2.7 | 1.0 - 4.8 |
| radio | 2.9 | 2.1 - 3.9 |
| paid_social | 2.7 | 1.3 - 4.3 |

**Separability.** The channels' spend patterns are not tightly linked (spend correlations 0.1-0.5; posterior correlations of their effects between -0.2 and 0.06), so all three are separately estimated. Radio is the best determined; print is the most uncertain. The three ROAS values are statistically indistinguishable, so the data do not support ranking them.

**Confounding: suspected omitted variable.** The unrecorded price promotions (and possibly the author evening) are not in the model. Signs they matter:
- Revenue falls by about a third in Feb 2024, exactly when spend on all channels drops, which looks like a level shift rather than a smooth response.
- Model residuals are positively correlated with spend (0.07-0.25, strongest with *next* week's radio spend), and drift slowly (8-week average residual up to +/-0.5 sd). This is what you would expect if promotions raised both spend and sales.

If so, the ROAS figures above are probably **overstated**, and the intervals are too narrow because they reflect only statistical noise. Treat them as upper-leaning estimates. Recording promotion dates (even approximate) and adding them as a control, or running a geo/holdout test on one channel, would be the most valuable next steps.

Caveats: ROAS is an average over the observed period, not a marginal return; extra spend would return less because of saturation.
