# Marketing mix: ROAS summary

**Method:** linear regression of weekly revenue on spend, with the `demand` index as a control (117 weeks). ROAS is the revenue lost when a channel's spend is set to zero, divided by that channel's total spend. In a linear model that equals the spend coefficient. This is a simple model with no adstock or saturation, so carry-over effects are not modelled.

## Results
- **online_video, display, paid_social: not separable.** Their weekly spend moves in lockstep (correlation about 1.00, apparently a fixed split of one budget). The data cannot attribute revenue to any one of them. Together they return about 0.62 revenue per unit spent, with a standard error of about 0.10, but we do not report per-channel ROAS. To separate them, vary the budget split on purpose (for example, geo or time-based tests).
- **podcast: estimated ROAS about 1.08, 90% interval -0.09 to 2.25.** The interval is wide and includes zero, so podcast's return is positive on average but not well pinned down. Podcast spend varies independently of the others, which is why it can be estimated.

## Checks
- `demand` is a strong driver of revenue (about 650 revenue per index point) and is controlled for.
- Residuals averaged by quarter show no level shift (all within about ±60 on revenue near 9,100), so the office move leaves no visible mark. I found no sign of an omitted variable, so `confounding_flag` is "none". Something unobserved could still exist.
- The podcast interval is a normal approximation from the regression standard error. It was not checked with a Bayesian model.
