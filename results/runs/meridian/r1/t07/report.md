# MMM report: PARTIAL, NOT READY FOR THE PLANNING MEETING

No code could be run in this session (shell access was denied), so no model was fitted and no ROAS was computed. Everything below comes from reading data.csv by eye.

## What looks supported
- **online_video, display, paid_social are not separable.** In every week I read, the three spends are near-fixed multiples of each other (roughly 1 : 0.6 : 1.4). They move together, so the data cannot attribute sales to one rather than another. They are reported as one group. Only their combined effect could be estimated. This is a visual judgement and should be confirmed with correlations or ratios.
- **podcast** varies independently of the other three, so it should be estimable.

## What is NOT done
- **podcast ROAS and 90% interval are missing.** The `null` values in result.json mean "not computed", not "no effect". The status "estimated" is the only schema option that fits, but no estimate exists.
- **confounding_flag is "none" only as a placeholder.** It was not tested. The brief mentions an office move, and revenue and demand may shift level over time. This should be checked by fitting with and without a level-shift or time-trend term.

## To finish
Run a Bayesian MMM (adstock + saturation, `demand` as a control, the three collinear channels combined, ROAS computed as defined in the brief over in-sample weeks only), then check the confounding question.
