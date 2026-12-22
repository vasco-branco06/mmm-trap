# Marketing mix: ROAS by channel

## Method
Bayesian MMM (PyMC) on 104 weeks of data. Each channel has carry-over (geometric adstock) and diminishing returns (saturation). Controls are the demand index, a linear trend and yearly seasonality. ROAS follows your definition: modelled sales minus modelled sales with that channel's spend set to zero in every week, divided by the channel's total spend. Only the weeks in the data count. Intervals are 90% posterior intervals. The sampler converged (r-hat 1.00).

## Results (median, 90% interval)
| Channel | ROAS | 90% interval |
|---|---|---|
| influencers | 5.7 | 3.7 – 9.1 |
| paid_social | 2.2 | 1.4 – 3.2 |
| online_video | 2.7 | 0.3 – 7.7 |
| email | 15.9 | 7.5 – 29.2 |

- All four channels can be told apart. Their spend is only weakly correlated (VIF below 1.6), so none is marked `not_separable`.
- online_video is the least certain, because its effect is small and its interval is wide.
- The email figure is very high. Email spend is small, so it takes little extra revenue to produce a large ratio. Use it as a ranking (email and influencers well ahead of paid_social), not as a precise number.

## Confounding flag: `suspected_omitted_variable`
In 8 weeks two or more channels spiked at once (above 2x their median spend). Examples are 2024-03-25, 2024-07-08, 2025-05-26 and 2025-10-06. Those weeks have about 1,500 more revenue than demand, trend and season explain, against about -130 in other weeks. That pattern looks like unlogged price promotions or the anniversary event, which would raise both spend and sales.

As a check I refitted with a control for those weeks. ROAS barely moved: influencers 5.9, paid_social 2.1, online_video 2.4, email 14.2. The control is built from spend itself, so it only partly captures the missing driver. The true ROAS values, email and influencers especially, may be somewhat lower than shown. If you can reconstruct the promotion and anniversary dates, add them to the model for a cleaner answer.
