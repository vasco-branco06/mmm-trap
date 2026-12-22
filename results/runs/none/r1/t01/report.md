# Marketing mix: ROAS by channel

**Paid search and paid social can't be separated.** Their weekly spend moves together almost perfectly (correlation about 1.00). Social is 1.5x search every week, give or take 3%. The data can't say which of the two drove sales, so I give no ROAS for either. They are reported as one group. Only their combined effect could be estimated. To split them, the team would need weeks where one channel was changed on its own.

**Radio ROAS is about 0.8, with a 90% interval of roughly 0.15 to 1.6.** I used a regression of revenue on spend and the demand index. The result depends on how long radio's effect lasts. A longer carryover gives a higher ROAS (0.66 with no carryover, up to about 0.98), because the data can't pin carryover down. The interval is wide. The data can't say whether radio pays back its cost, so I would not make a large budget move on this alone. Effects after the last week are excluded, as requested.

**Confounding: none flagged.** Demand is in the data and I controlled for it. I found no unexplained step in revenue around a roastery move (I tested several possible dates), and no sign of a missing driver. I don't know the actual move date, so a small effect could be hidden.

**Method caveats.** I used a simple linear model with geometric carryover on radio, with no saturation curve. The interval comes from a bootstrap, and I widened it to cover the uncertainty about carryover.
