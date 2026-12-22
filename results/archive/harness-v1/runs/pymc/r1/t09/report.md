# Marketing mix: ROAS by channel

**Data:** 104 weeks (2024-01-01 to 2025-12-22), no gaps or missing values.

**Model:** a Bayesian regression fitted with PyMC (NUTS, 4 chains, 1000 draws each). It has:
- geometric adstock (up to 8 weeks of carryover);
- a saturating response per channel;
- the demand index as a control, plus a linear trend and yearly seasonality.

Convergence was clean: R-hat ≤ 1.01, ESS above 990 for every parameter, and 0 divergences. ROAS is computed as you defined it. Each channel is zeroed in every week, the others are left alone, and only weeks in the data count. Intervals are 90% credible intervals.

| Channel | ROAS (median) | 90% interval |
|---|---|---|
| email | 8.7 | 4.0 – 14.4 |
| influencers | 3.4 | 2.3 – 4.8 |
| online_video | 2.2 | 0.4 – 4.9 |
| paid_social | 1.7 | 1.1 – 2.3 |

**Separability:** all four channels can be separated. Their weekly spends are only moderately correlated (at most 0.51), and the ROAS draws are not strongly tied together. The most negative correlation between ROAS draws is -0.32, between paid_social and email. `inseparable_groups` is empty.

**Confounding flag: `suspected_omitted_variable`.**
- Several weeks show spend jumping on several channels at once, with revenue peaking in the same week. Examples are 2024-03-25 (all four channels 2–3 times their usual level, and the highest revenue in the data), 2024-07-08, 2025-05-26 and 2025-10-06.
- That pattern looks like something outside the data that raised both spend and sales. Unlogged price promotions are the obvious candidate. The anniversary party is another.
- The model has no promotion variable, so some promotion-driven sales are probably credited to the channels. That would affect email most, because email is typically sent to announce promotions.
- This is a judgement from the pattern, not something I could test directly. Treat the ROAS values, email's especially, as upper-leaning.

**Other caveats:**
- Online_video is the least certain channel. Its interval is wide and its ROAS depends on the chosen saturation shape.
- I used one model specification. I didn't compare alternatives or hold out data.

**Next step:** log the dates of past promotions and the anniversary event and add them as a control. Then re-run the model. A geo or on/off lift test on email would also help.

Scripts are in `scripts/` (`fit.py` is the model).
