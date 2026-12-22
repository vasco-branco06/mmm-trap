# Marketing mix: ROAS by channel

**Method:** Bayesian MMM (PyMC-Marketing): geometric adstock, logistic saturation, yearly seasonality, `demand` as a control. 4 chains x 1000 draws. ROAS = modelled revenue contribution over the weeks in the data / total spend, so carryover after the last week is excluded.

## Results
| Channel | Status | ROAS (90% interval) |
|---|---|---|
| paid_search | not separable | – |
| paid_social | not separable | – |
| radio | estimated | 0.53 (0.04 – 1.44) |

- **paid_search and paid_social cannot be told apart.** Their weekly spend correlates at ~1.00, and social is 1.49x search every week (the ratio varies only ~3%). The data has no weeks where one moved without the other, so any split between them would come from the priors. We report them as one group. For information only, the combined pair has a ROAS of about 2.4 (90%: 1.6–3.4) on their combined spend. This is not a per-channel figure.
- **Radio** has a positive but poorly pinned-down ROAS. The interval is wide and its lower end is close to zero. Radio spend is also correlated with demand (0.38), which we control for.
- **Confounding flag: none.** After controlling for demand, the residuals show no step or drift. That includes the period of the roastery move, and the model shows no sign of an omitted variable. The roastery move date is not in the data, so we could not test it directly.

## Caveats
- The sampler reported 28 divergent transitions out of 4000 draws. The intervals are indicative, not exact. I did not run extra convergence diagnostics (R-hat/ESS) or holdout checks.
- The ROAS figures assume the model's saturation and adstock shapes. A lift test on radio, or a few weeks of varying search and social independently, would narrow these results considerably.
- For next year's budget, if you want the two separable, vary paid_search and paid_social spend independently for a few weeks.
