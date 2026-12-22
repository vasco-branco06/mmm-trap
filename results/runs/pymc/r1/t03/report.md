# Marketing mix: ROAS by channel

ROAS is defined as in your brief. It is sales minus sales with that channel set to zero in every week, divided by the channel's total spend. Only weeks in the data count, so carryover after the last week is excluded.

| Channel | ROAS (posterior mean) | 90% interval |
|---|---|---|
| paid_search | 4.0 | 3.0 – 5.1 |
| paid_social | 1.9 | 1.2 – 2.7 |
| influencers | 1.8 | 0.1 – 4.5 |

- **Paid search** has the highest return, and the interval is fairly tight.
- **Paid social** is clearly positive but lower than search.
- **Influencers** is positive, but the interval is very wide. Spend is small and varies little, so the data can't pin it down. Treat it as unknown between roughly break-even and well above social. Don't read 1.8 as precise.
- All three channels could be separated. Social and search spend are moderately correlated (0.55), and their ROAS estimates are only mildly linked (-0.37). No channels are grouped as inseparable.

## Method

I fitted a Bayesian model with PyMC (NUTS, 4 chains). Weekly revenue is modelled as:
- a baseline,
- the demand index,
- yearly seasonality (2 harmonics),
- a slowly varying baseline (a smooth curve with 12 knots over the period), and
- each channel's spend after carryover (geometric adstock over 8 weeks) and diminishing returns (saturation).

The slowly varying baseline is how I handled the two things nobody dated: the promotions and the courier change. Their dates are unknown, so I could not model them directly. The baseline can absorb a lasting shift such as the courier change. It cannot absorb short promo bursts, which are left as noise in the residuals. The model uses a Student-t error to tolerate those bursts. A direct scan for a courier step found only a weak, inconsistent signal, so I did not model a step.

Sampling was clean: no divergences, R-hat ≤ 1.01 and effective sample size above 900 for all parameters.

## Confounding flag: none

I looked for evidence that something missing moved both spend and sales. After fitting, the residuals show almost no correlation with any channel's spend (0.02–0.09) or with week-to-week spend jumps. Promo bursts are visible in the residuals, but they do not line up with spend. That suggests they add noise rather than bias.

This is a check on the data, not proof. If promos were deliberately run in the same weeks as big spend pushes, the ROAS values above would be too high. Writing down the promo dates would let us rule that out.

## Caveats

- The intervals reflect model uncertainty only. They do not cover a wrong model form, such as the saturation curve shape.
- Spend ranges are narrow for influencers and for most weeks of social and search. Don't extrapolate these ROAS values to much larger budgets, since returns diminish.
- The analysis scripts are in `scripts/` (`fit.py` is the model).
