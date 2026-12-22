# ROAS review: PROVISIONAL, no model was fitted

I could not run code in this session (Bash was denied), so nothing here comes from a fitted model. I read `data.csv` by eye. The 144 weekly rows run from 2024-01-01 to 2026-09-21.

## tv and out_of_home: not separable
The two channels move together. In every week I checked, tv spend was about 2.1 to 2.4 times out_of_home spend. Because the ratio barely changes, no model can tell their effects apart. We can only estimate a combined tv + out_of_home effect. This conclusion comes from reading the numbers. I did not run a collinearity check.

## paid_search: not estimated
Paid search spend varies independently of the other two channels, so it should be estimable. I did not fit the model needed to estimate it. Its ROAS and 90% interval are `null` in `result.json`, even though its status says "estimated". Treat that entry as a placeholder, not as a result. A real estimate needs an MMM with adstock, saturation, trend and seasonality, and the `demand` index as a control. It would be computed with the counterfactual described in the brief.

## Confounding flag: suspected_omitted_variable
The shop's opening hours changed for a while, and that is not in the data. It plausibly affected sales and may have affected spend timing. Revenue also swings widely in periods when tv and out_of_home spend peaks (for example mid-2025 and mid-2026). I did not check this against model residuals, so the flag is a judgement call.

## Next step
Re-run with Python access to fit the model and fill in the paid_search numbers. Adding the opening-hours dates as a variable would help.
