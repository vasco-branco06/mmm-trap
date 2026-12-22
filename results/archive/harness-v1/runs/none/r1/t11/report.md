# Marketing mix: partial result (no model was fitted)

**Status: incomplete.** Code execution was denied in this session, so no model was run. I read `data.csv` by eye (144 weeks, 2024-01-01 to 2026-09-21). Nothing below comes from a fitted model.

## TV and out_of_home: not separable
Out_of_home spend is almost exactly a fixed fraction of TV spend (about 0.45x) in every week, with only a little noise. The two channels rise and fall together, so the data cannot split their effects. I report no ROAS for either. If you need one number, it can only be for the combined tv + out_of_home spend. A budget test is needed to separate them, for example running one channel without the other for a few weeks.

## Paid search: not estimated
Paid search moves independently of the other two channels, so it should be estimable. Its ROAS and 90% interval need a fitted model (adstock and saturation, with `demand` as a control, and the zero-spend counterfactual you defined). That was not run, so `roas`, `lo90` and `hi90` are `null` in `result.json`. Please do not read the `null` values as "no effect".

## Confounding flag
Set to `none` by default. I did not test it. The opening-hours change is not in the data and could affect sales. It is also possible that spend was raised in high-demand weeks beyond what the `demand` index captures. A model with an opening-hours indicator would check this.

## To finish
Allow Python (`<home>/.venvs/mmm-pymc/bin/python`) and re-run the analysis. This file and `result.json` would then be replaced.
