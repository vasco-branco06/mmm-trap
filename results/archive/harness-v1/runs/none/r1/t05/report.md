# Channel ROAS – summary

**Method.** Weekly revenue is modelled as a baseline plus `demand` plus each channel's spend, with carry-over (geometric adstock) fitted per channel. `demand` is included because it drives both sales (very strongly, r≈0.96) and, mildly, spend. Leaving it out would overstate every channel. ROAS follows your definition: modelled sales minus sales with that channel set to zero in all weeks, divided by its total spend, counting only effects inside the data window. The 90% intervals come from 400 residual bootstrap refits that include re-estimating the carry-over.

| Channel | ROAS | 90% interval | Read |
|---|---|---|---|
| paid_search | 2.6 | 1.8 – 3.9 | Clearly positive; the best-supported result. |
| radio | 1.4 | 0.3 – 2.7 | Probably positive, imprecise. |
| tv | 1.3 | 0.6 – 2.0 | Probably positive, moderate carry-over (~0.8 weekly). |
| print | -0.9 | -3.4 – 1.9 | Not distinguishable from zero. A negative value is not real; it is noise. |

**Caveats**
- Print spend is small and varies little, so its estimate is very uncertain. Read it as "no detectable return", not as "print loses money".
- All four channels could be separated, because their spend patterns are not collinear, so none is flagged `not_separable`.
- Confounding flag is `none`: after controlling for `demand`, the residuals show no autocorrelation or leftover pattern that would suggest a missing driver. Any unobserved driver that moved spend and sales together would not show up this way, so this is a judgement, not proof.
- The model is linear in spend (no saturation), so ROAS is an average over the observed range. It does not predict the return from large budget increases.
- The brief mentions a new finance lead. That is not in the data and was not used.
