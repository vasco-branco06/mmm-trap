# Media ROAS review

**Paid search: ROAS about 3.5** (90% interval 2.8 to 4.3). Each extra unit spent returned about 3.5 units of revenue in the weeks covered.

**TV and out-of-home: cannot be separated.** Their weekly spend moves together almost exactly (correlation 1.00, TV is 2.04–2.41× out-of-home every week). The data cannot say which one drove sales, so I give no ROAS for either. Only the pair together could be evaluated, and only if they keep a fixed ratio. To separate them, vary one without the other (for example, a regional or timed test).

**Possible missing driver.** The change in shop opening hours is not in the data. It plausibly affected sales, and possibly spend. Residual revenue drifts in multi-week runs after controlling for demand, which fits such a missing factor, so I flagged `suspected_omitted_variable`. If it is real, the paid search figure could be biased. Adding the opening hours per week would let me check.

**Method.** Linear regression of revenue on paid search, TV (with carry-over), the demand index and a time trend. ROAS is the fitted revenue with and without paid search spend, divided by total paid search spend, within the data weeks only. The interval comes from a block bootstrap of the residuals. Carry-over assumptions barely changed the paid search result. This is a simple model, not a full Bayesian MMM, and the interval does not cover omitted-variable bias.
