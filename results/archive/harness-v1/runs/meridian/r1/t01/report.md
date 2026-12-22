# Return on ad spend: what the data can and cannot say

130 weeks, January 2024 to June 2026. ROAS is revenue added per unit of currency spent, compared with spending nothing on that channel. It is revenue, not profit.

## Answers

| Channel | ROAS | 90% interval | How much to trust it |
|---|---|---|---|
| paid_search | cannot be separated | | |
| paid_social | cannot be separated | | |
| radio | 0.75 | 0.21 to 2.12 | Low |
| *search and social together* | *about 2.8* | *1.9 to 4.8* | *Moderate that they pay back revenue, low on the exact figure* |

## Paid search and paid social

The two budgets have moved in lockstep. Social was about 1.5 times search almost every week (correlation 0.997). When both always rise and fall together, sales cannot show which one did the work. A model will still print a number for each, but the split comes from its assumptions. In our three-channel run, search moved from 1.8 to 0.8 when we only changed the starting assumption.

The combined figure is better supported, with two limits:

- **It applies to the two together, in the current mix.** It says nothing about moving money from one to the other.
- **It depends on how returns taper as spend rises.** You have never had a week near zero spend, so that part of the curve is assumed. The data fits a tapering curve better than a straight line. A straight line gives about 1.3, and some sharply tapering curves give more than 4. The interval in the table does not cover all of this.

It is also an average over all the spend, not the return on the next euro, which is likely to be lower.

## Radio

Radio can be told apart from the other channels, but its effect is too small or noisy to measure well.

- 0.75 means the central estimate is that radio brings in less revenue than it costs.
- The model assumes advertising cannot reduce sales, and starts from a guess of about 1.2. With a lower or looser guess the estimate is 0.4 to 0.5.
- A simpler least-squares check without those assumptions gives about 0.2 and cannot rule out zero.

So do not read the lower end of 0.21 as proof that radio does something. The data neither shows that radio works nor rules out that it roughly pays back its cost in revenue.

## Hidden factors and the roastery move

We found no sign that something missing from the data drove both spend and sales, so the flag is `none`. Your demand index is in the model. Future search and social spend does not "predict" current sales, as it might if budgets were chasing something we cannot see. This check cannot rule a hidden factor out.

We do not have the date of the roastery move. We searched for a lasting jump in sales at any week. The best candidate (around April 2024) is weak, especially after trying so many weeks. Adding a jump there, or at March 2025, changed the combined figure very little (2.8 to 2.9) and radio modestly (0.71 to 0.86). **Please send us the date**, and say whether the move changed capacity, prices or opening days.

## For next year's budget

1. **Do not set the search and social split from this analysis.**
2. **Break the lockstep.** For 8 to 12 weeks, change one of the two while holding the other steady, then swap. Make the changes large (for example, plus or minus 50%) and decide the weeks in advance, not in response to sales. This may not be long enough for a precise answer, but it gives the next model something to work with.
3. **Test radio by switching it off and on** in blocks of a few weeks, or in one area if your stations allow it.
4. **Check margins.** A ROAS of 2.8 only makes money if gross margin is above about 36% (1 ÷ 2.8).

## Method

The model is Google's Meridian, a Bayesian marketing mix model, with weekly revenue, the demand index, carryover of up to 8 weeks and diminishing returns. The headline figures are medians. Radio comes from the model that treats search and social as one channel.

- **Fit:** it explains 90% of the week-to-week variation, with a typical error of 2%. This is measured on the same data it was fitted to.
- **Sampling:** the chains agree (maximum R-hat 1.01). There were a few divergent draws (under 1%).
- **Other settings tried:** looser and lower starting assumptions, carryover of 2 or 16 weeks, a flexible baseline, and the two roastery dates. Across these, search plus social was 2.6 to 3.0 and radio 0.42 to 0.86.

## Files

- `build_model.py`: the Meridian runs (`main`, `three` and the sensitivity runs).
- `checks.py`: the lead and lag check and the roastery date search.
- `shape.py`: the comparison of curve shapes.
- `model_build/`: data quality reports (`eda_*.html`) and saved model draws (`posterior_*.nc`). The full Meridian model file was not saved because an optional component is not installed.
