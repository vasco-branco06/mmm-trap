# Marketing mix: ROAS by channel

**Method.** Bayesian weekly model (PyMC): revenue explained by demand, a trend, yearly seasonality, and each channel's spend with carry-over (adstock) and diminishing returns. ROAS follows your definition. It is the model's sales minus the same model with that channel's spend set to zero in every week, divided by that channel's total spend, using only the weeks in the data. Intervals are 90% credible intervals. Sampling was clean (R-hat 1.00).

| Channel | ROAS | 90% interval |
|---|---|---|
| influencers | 4.9 | 3.2 – 6.7 |
| paid_social | 1.9 | 1.2 – 2.7 |
| online_video | 2.5 | 0.2 – 6.3 |
| email | 14.2 | 7.0 – 23.1 |

All four channels could be told apart. Their spends are only weakly correlated (condition number about 2), so none is flagged `not_separable`.

**Confounding flag: suspected_omitted_variable.** You said price promotions ran without being logged. Several signs point to something missing from the data:
- Model residuals are skewed to the right: there are unexplained sales spikes with no matching spend.
- In those high-residual weeks, paid_social spend was about 35% above normal and email spend about 60% above normal.

If promotions lifted sales and were also supported with ad spend, the model gives some of the promotion effect to the channels. The most exposed channels are **email** and **paid_social**. Email's 14x is very likely overstated, and its interval does not cover that risk. Treat email as an upper bound, not a firm figure.

**Other caveats.**
- Online_video has the widest interval, with a lower end near zero. Its spend varies little relative to its effect.
- Only the 104 weeks in the data count, so effects arriving after the last week are left out, as you asked.

**Recommendation.** Rebuild the promotion calendar from invoices, pricing history or the website. Add it to the model and re-run before any budget decision, especially on email.
