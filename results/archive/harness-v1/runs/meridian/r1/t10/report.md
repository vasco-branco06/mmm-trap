# Status: analysis NOT completed

No ROAS estimates were produced. The Bash tool was denied in this session, so no model could be fitted. `result.json` was deliberately not written, because any numbers in it would be invented.

## Observations from reading data.csv (no modelling)
- 143 weekly rows, 2024-01-01 to 2026-09-21.
- `demand` spikes coincide with spend spikes in all four channels (for example the weeks of 2025-05-12 and 2026-01-26). This suggests an omitted driver of both spend and sales, so the confounding flag would probably be `suspected_omitted_variable`. This is unconfirmed.
- `tv` and `online_video` often spike in the same weeks. Whether they can be separated needs a collinearity check and a model.

## To finish
Re-run with Bash allowed. The plan is a Bayesian MMM with adstock, saturation, and demand and seasonality controls. ROAS would be computed with the zero-out definition in brief.md, using in-sample weeks only, with 90% posterior intervals.
