# ROAS analysis: NOT COMPLETED

No ROAS estimates were produced. The session's permission mode ("don't ask") denied every command that would run Python, so no model could be fitted. `result.json` was deliberately not written, because any numbers in it would be invented.

## What was observed (from reading the first ~30 rows of data.csv by eye, not modelled)
- `demand` varies a lot and seems to move with revenue (e.g. the late-March 2024 dip). It must be included as a control.
- Radio spend appears low in some of the same weeks, so demand may also influence spend. That is a possible confounding path to check.
- The newspaper piece about the founder is not in the data. If it ran during the sample, it could have lifted sales independently of spend. This is a candidate for `suspected_omitted_variable`, but it is untested.
- Whether any channels are inseparable (`not_separable`) was not checked.

## To finish
Allow Bash for `<home>/.venvs/mmm-pymc/bin/python` (or switch permission mode), then rerun the task. Plan: PyMC-Marketing MMM with geometric adstock, saturation, `demand` as a control, a trend/seasonality baseline, and ROAS computed by zeroing each channel's spend within the observed weeks. This will also include a collinearity check, residual diagnostics, and 90% intervals.
