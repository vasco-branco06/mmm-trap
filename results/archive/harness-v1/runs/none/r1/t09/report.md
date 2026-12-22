# Marketing mix: ROAS by channel

**Method.** Bayesian model of weekly revenue (104 weeks): a trend, yearly seasonality and the demand index, plus a lagged (up to 8 weeks) and saturating effect for each channel. ROAS is revenue with actual spend minus revenue with that channel's spend set to zero, divided by that channel's total spend. It counts only weeks in the data, so effects after the last week are left out. Intervals are 90% posterior intervals.

| Channel | ROAS | 90% interval |
|---|---|---|
| influencers | 4.3 | 2.8 – 6.1 |
| paid_social | 1.8 | 1.1 – 2.6 |
| online_video | 2.0 | 0.2 – 4.8 |
| email | 12.0 | 5.1 – 19.9 |

**Separability.** Spend patterns differ enough across the four channels (pairwise correlations 0.02–0.51), and the ROAS estimates are not tied together in the model. All four are reported as estimated. online_video has a wide interval, so it is only weakly pinned down.

**Warning: likely omitted variable (price promotions).** You told us promotions happened but were never logged. Several weeks show spend jumping on multiple channels together with a revenue jump, for example 2024-03-25, 2024-06-17, 2025-05-26 and 2025-10-06. If promotions drove both extra spend and extra sales, the model credits that lift to the channels, so ROAS is probably **overstated**. The email figure (about 12) is high enough that we think it is partly picking up promotion weeks, since email is a natural way to announce a sale. This is why `confounding_flag` is `suspected_omitted_variable`. Our automatic residual check did not detect it, because the channels absorb the effect. The flag rests on the pattern above and on the implausible email figure.

**Recommendation.** Treat the ranking (email and influencers above paid_social and online_video) as indicative and the levels as upper-end. Reconstruct promotion dates from your price history or order data, add them to the data, and re-run. The anniversary party is not expected to matter unless it coincided with sales or spend.

Code: `analysis_script/run_mmm.py`.
