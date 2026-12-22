# ROAS summary

**Method:** a simple regression of weekly revenue on adstocked channel spend and the demand index. I used a geometric carry-over of about 0.3 and treated the demand index as a control. I did not fit a full Bayesian MMM (Meridian or PyMC). My shell access was denied partway through, so the numbers are approximate.

## Paid search and paid social: not separable
The two series move in lockstep. Their correlation is about 1.00, and social spend is a near-constant 1.5x search spend (ratio 1.36 to 1.61). The data can't say which of the two drives sales. I report them as one inseparable group and give no ROAS for either. Their combined effect is clearly positive, but I haven't converted it into a group ROAS. To separate them, you would need to vary their budgets independently, for example with a geo or time-based test.

## Radio: estimated, but uncertain
Radio ROAS is about 0.5, with a rough 90% interval of -0.2 to 1.2. The estimate is imprecise and depends on the carry-over assumption. The radio coefficient ranged from 0.13 to 0.66 as I changed it. Radio is also correlated with demand (0.38), so some of its apparent effect could really be demand. The data can't rule out zero return, and it can't show a return above 1.

## Confounding flag: none, with a caveat
Demand is in the data and explains most of the variation in revenue (correlation 0.90). The residuals showed no clear step change. I did not finish a formal test for a break around the roastery move, so a missed effect from it can't be ruled out. If you know the move date, check it against the revenue and spend patterns.
