# Marketing mix results

**Method.** Bayesian MMM (PyMC-Marketing): geometric adstock (up to 6 weeks), saturating response per channel, market demand as a control, and yearly seasonality. ROAS is the sum of each channel's modelled contribution over the 104 weeks, divided by that channel's total spend. This equals "sales with minus sales with the channel zeroed", since the model is additive and carry-over after the last week is excluded. Intervals are 90% credible intervals.

| Channel | ROAS | 90% interval |
|---|---|---|
| email | 9.4 | 4.1 – 15.2 |
| influencers | 3.7 | 2.5 – 5.0 |
| online_video | 2.7 | 0.5 – 5.5 |
| paid_social | 1.7 | 1.2 – 2.2 |

**Separability.** Spends are not collinear (condition number about 2, pairwise correlations at most 0.5), so all four channels can be told apart. Online video is the least certain, because its spend range is narrow and the response is only loosely pinned down. Email has high ROAS but sits on small spend and is highly saturating, so don't read it as "move lots of budget to email".

**Confounding.** I flagged `none`. The model fits well (R² about 0.86). Residuals are not correlated with any channel's spend or with demand, and show no autocorrelation or drift over time. Only 3 weeks are beyond 2 SD, and that is about what chance predicts.

**Caveat.** The unlogged price promotions are a real risk. If promotions were run together with heavier spend, some of their sales lift would be credited to the channels, and this model could not detect that. The sign of that bias would be upward. A few weeks have joint spend bursts, which is the kind of pattern this would produce. Please log promo weeks and refit. The anniversary party itself is an internal event and shouldn't affect sales.
