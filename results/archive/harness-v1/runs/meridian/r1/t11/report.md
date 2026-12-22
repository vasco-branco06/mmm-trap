# Media ROAS review: INCOMPLETE

**Status:** no model was fitted. The analysis environment (Bash) was denied in this session, so everything below comes from reading `data.csv` by eye.

## What I can say
- **tv and out_of_home cannot be told apart.** Out_of_home spend is a near-constant fraction of tv spend (about 0.43-0.47) in every week I checked. Their effects cannot be separated, so both are `not_separable`. Treat them as one combined TV+OOH budget. This is a visual observation and has not been confirmed with a correlation or a fit.
- **paid_search** varies independently of the other two, so it should be estimable. **No ROAS has been computed.** `roas`, `lo90` and `hi90` are `null` in `result.json`. This is a placeholder, not a finding.
- **confounding_flag** is `none` by default, not by evidence. The change in shop opening hours is not in the data and could have moved both spend and sales. It needs checking once a model is fitted.

## What remains
Fit a Bayesian MMM (adstock + saturation, `demand` as a control, with allowance for the opening-hours period). Compute ROAS with the brief's zero-out definition over the observed weeks only. Take 90% intervals from the posterior for paid_search. Then revisit the confounding flag from the residuals.
