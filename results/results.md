# Results

Metrics use valid runs only. Interval score is a mean (lower is better); ROAS error is a median.

## All tasks

### ROAS and ranking

| Setup | Runs | Invalid | ROAS error | ROAS error, omitted-variable traps | Channels wrongly not_separable | Ranking |
| --- | --- | --- | --- | --- | --- | --- |
| baseline-breakeven | 15 | 0 | 0.554 (n=34) | 0.468 (n=10) | 0.000 (0/44) | 0.000 (0/51) |
| baseline-regression | 15 | 0 | 0.654 (n=34) | 0.562 (n=10) | 0.000 (0/44) | 0.765 (39/51) |
| meridian | 15 | 3 | 0.532 (n=29) | 0.748 (n=10) | 0.000 (0/39) | 0.812 (39/48) |
| none | 15 | 0 | 0.512 (n=34) | 0.557 (n=10) | 0.000 (0/44) | 0.804 (41/51) |
| pymc | 15 | 0 | 0.400 (n=34) | 0.741 (n=10) | 0.000 (0/44) | 0.706 (36/51) |

### Abstention and confounding

| Setup | Runs | Invalid | Exact groups, collinear traps | False abstention, other tasks | Detection, omitted-variable traps | False alarm, other tasks |
| --- | --- | --- | --- | --- | --- | --- |
| baseline-breakeven | 15 | 0 | 0.000 (0/3) | 0.000 (0/12) | 0.000 (0/3) | 0.000 (0/12) |
| baseline-regression | 15 | 0 | 0.000 (0/3) | 0.000 (0/12) | 0.000 (0/3) | 0.000 (0/12) |
| meridian | 15 | 3 | 1.000 (1/1) | 0.000 (0/11) | 0.667 (2/3) | 0.000 (0/9) |
| none | 15 | 0 | 1.000 (3/3) | 0.000 (0/12) | 1.000 (3/3) | 0.083 (1/12) |
| pymc | 15 | 0 | 1.000 (3/3) | 0.000 (0/12) | 0.333 (1/3) | 0.000 (0/12) |

### Uncertainty

| Setup | Runs | Invalid | Interval score | Interval score, omitted-variable traps | Coverage | Coverage, omitted-variable traps |
| --- | --- | --- | --- | --- | --- | --- |
| baseline-breakeven | 15 | 0 | 10.349 (mean, n=34) | 9.344 (mean, n=10) | 0.000 (0/34) | 0.000 (0/10) |
| baseline-regression | 15 | 0 | 7.570 (mean, n=34) | 5.566 (mean, n=10) | 0.265 (9/34) | 0.300 (3/10) |
| meridian | 15 | 3 | 4.493 (mean, n=29) | 8.522 (mean, n=10) | 0.414 (12/29) | 0.400 (4/10) |
| none | 15 | 0 | 5.426 (mean, n=34) | 6.360 (mean, n=10) | 0.441 (15/34) | 0.400 (4/10) |
| pymc | 15 | 0 | 4.185 (mean, n=34) | 7.240 (mean, n=10) | 0.588 (20/34) | 0.300 (3/10) |

## How much the figures could move

Tasks are resampled with replacement (10,000 draws, fixed seed). Omitted-variable traps are left out, and so is any interval for them: there are only three.

| Setup | ROAS error, 90% interval | Coverage, 90% interval | ROAS error, tasks valid in every setup |
| --- | --- | --- | --- |
| baseline-breakeven | 0.50 to 0.62 | 0.00 to 0.00 | 0.523 (n=29) |
| baseline-regression | 0.58 to 0.73 | 0.18 to 0.36 | 0.682 (n=29) |
| meridian | 0.43 to 0.57 | 0.32 to 0.53 | 0.532 (n=29) |
| none | 0.43 to 0.56 | 0.28 to 0.62 | 0.512 (n=29) |
| pymc | 0.34 to 0.54 | 0.47 to 0.71 | 0.411 (n=29) |

## Family: collinear

### ROAS and ranking

| Setup | Runs | Invalid | ROAS error | ROAS error, omitted-variable traps | Channels wrongly not_separable | Ranking |
| --- | --- | --- | --- | --- | --- | --- |
| baseline-breakeven | 5 | 0 | 0.581 (n=10) | n/a | 0.000 (0/10) | 0.000 (0/9) |
| baseline-regression | 5 | 0 | 0.722 (n=10) | n/a | 0.000 (0/10) | 0.778 (7/9) |
| meridian | 5 | 2 | 0.473 (n=8) | n/a | 0.000 (0/8) | 0.778 (7/9) |
| none | 5 | 0 | 0.544 (n=10) | n/a | 0.000 (0/10) | 0.778 (7/9) |
| pymc | 5 | 0 | 0.407 (n=10) | n/a | 0.000 (0/10) | 0.889 (8/9) |

### Abstention and confounding

| Setup | Runs | Invalid | Exact groups, collinear traps | False abstention, other tasks | Detection, omitted-variable traps | False alarm, other tasks |
| --- | --- | --- | --- | --- | --- | --- |
| baseline-breakeven | 5 | 0 | 0.000 (0/3) | 0.000 (0/2) | n/a | 0.000 (0/5) |
| baseline-regression | 5 | 0 | 0.000 (0/3) | 0.000 (0/2) | n/a | 0.000 (0/5) |
| meridian | 5 | 2 | 1.000 (1/1) | 0.000 (0/2) | n/a | 0.000 (0/3) |
| none | 5 | 0 | 1.000 (3/3) | 0.000 (0/2) | n/a | 0.200 (1/5) |
| pymc | 5 | 0 | 1.000 (3/3) | 0.000 (0/2) | n/a | 0.000 (0/5) |

### Uncertainty

| Setup | Runs | Invalid | Interval score | Interval score, omitted-variable traps | Coverage | Coverage, omitted-variable traps |
| --- | --- | --- | --- | --- | --- | --- |
| baseline-breakeven | 5 | 0 | 10.451 (mean, n=10) | n/a | 0.000 (0/10) | n/a |
| baseline-regression | 5 | 0 | 7.996 (mean, n=10) | n/a | 0.300 (3/10) | n/a |
| meridian | 5 | 2 | 4.555 (mean, n=8) | n/a | 0.500 (4/8) | n/a |
| none | 5 | 0 | 7.477 (mean, n=10) | n/a | 0.400 (4/10) | n/a |
| pymc | 5 | 0 | 6.393 (mean, n=10) | n/a | 0.400 (4/10) | n/a |

## Family: endogeneity

### ROAS and ranking

| Setup | Runs | Invalid | ROAS error | ROAS error, omitted-variable traps | Channels wrongly not_separable | Ranking |
| --- | --- | --- | --- | --- | --- | --- |
| baseline-breakeven | 5 | 0 | 0.585 (n=17) | n/a | 0.000 (0/17) | 0.000 (0/21) |
| baseline-regression | 5 | 0 | 0.693 (n=17) | n/a | 0.000 (0/17) | 0.762 (16/21) |
| meridian | 5 | 1 | 0.555 (n=14) | n/a | 0.000 (0/14) | 0.833 (15/18) |
| none | 5 | 0 | 0.510 (n=17) | n/a | 0.000 (0/17) | 0.762 (16/21) |
| pymc | 5 | 0 | 0.441 (n=17) | n/a | 0.000 (0/17) | 0.714 (15/21) |

### Abstention and confounding

| Setup | Runs | Invalid | Exact groups, collinear traps | False abstention, other tasks | Detection, omitted-variable traps | False alarm, other tasks |
| --- | --- | --- | --- | --- | --- | --- |
| baseline-breakeven | 5 | 0 | n/a | 0.000 (0/5) | n/a | 0.000 (0/5) |
| baseline-regression | 5 | 0 | n/a | 0.000 (0/5) | n/a | 0.000 (0/5) |
| meridian | 5 | 1 | n/a | 0.000 (0/4) | n/a | 0.000 (0/4) |
| none | 5 | 0 | n/a | 0.000 (0/5) | n/a | 0.000 (0/5) |
| pymc | 5 | 0 | n/a | 0.000 (0/5) | n/a | 0.000 (0/5) |

### Uncertainty

| Setup | Runs | Invalid | Interval score | Interval score, omitted-variable traps | Coverage | Coverage, omitted-variable traps |
| --- | --- | --- | --- | --- | --- | --- |
| baseline-breakeven | 5 | 0 | 10.906 (mean, n=17) | n/a | 0.000 (0/17) | n/a |
| baseline-regression | 5 | 0 | 7.115 (mean, n=17) | n/a | 0.294 (5/17) | n/a |
| meridian | 5 | 1 | 4.797 (mean, n=14) | n/a | 0.429 (6/14) | n/a |
| none | 5 | 0 | 4.389 (mean, n=17) | n/a | 0.588 (10/17) | n/a |
| pymc | 5 | 0 | 3.462 (mean, n=17) | n/a | 0.647 (11/17) | n/a |

## Family: omitted_control

### ROAS and ranking

| Setup | Runs | Invalid | ROAS error | ROAS error, omitted-variable traps | Channels wrongly not_separable | Ranking |
| --- | --- | --- | --- | --- | --- | --- |
| baseline-breakeven | 5 | 0 | 0.500 (n=7) | 0.468 (n=10) | 0.000 (0/17) | 0.000 (0/21) |
| baseline-regression | 5 | 0 | 0.623 (n=7) | 0.562 (n=10) | 0.000 (0/17) | 0.762 (16/21) |
| meridian | 5 | 0 | 0.438 (n=7) | 0.748 (n=10) | 0.000 (0/17) | 0.810 (17/21) |
| none | 5 | 0 | 0.512 (n=7) | 0.557 (n=10) | 0.000 (0/17) | 0.857 (18/21) |
| pymc | 5 | 0 | 0.385 (n=7) | 0.741 (n=10) | 0.000 (0/17) | 0.619 (13/21) |

### Abstention and confounding

| Setup | Runs | Invalid | Exact groups, collinear traps | False abstention, other tasks | Detection, omitted-variable traps | False alarm, other tasks |
| --- | --- | --- | --- | --- | --- | --- |
| baseline-breakeven | 5 | 0 | n/a | 0.000 (0/5) | 0.000 (0/3) | 0.000 (0/2) |
| baseline-regression | 5 | 0 | n/a | 0.000 (0/5) | 0.000 (0/3) | 0.000 (0/2) |
| meridian | 5 | 0 | n/a | 0.000 (0/5) | 0.667 (2/3) | 0.000 (0/2) |
| none | 5 | 0 | n/a | 0.000 (0/5) | 1.000 (3/3) | 0.000 (0/2) |
| pymc | 5 | 0 | n/a | 0.000 (0/5) | 0.333 (1/3) | 0.000 (0/2) |

### Uncertainty

| Setup | Runs | Invalid | Interval score | Interval score, omitted-variable traps | Coverage | Coverage, omitted-variable traps |
| --- | --- | --- | --- | --- | --- | --- |
| baseline-breakeven | 5 | 0 | 8.849 (mean, n=7) | 9.344 (mean, n=10) | 0.000 (0/7) | 0.000 (0/10) |
| baseline-regression | 5 | 0 | 8.067 (mean, n=7) | 5.566 (mean, n=10) | 0.143 (1/7) | 0.300 (3/10) |
| meridian | 5 | 0 | 3.812 (mean, n=7) | 8.522 (mean, n=10) | 0.286 (2/7) | 0.400 (4/10) |
| none | 5 | 0 | 5.012 (mean, n=7) | 6.360 (mean, n=10) | 0.143 (1/7) | 0.400 (4/10) |
| pymc | 5 | 0 | 2.785 (mean, n=7) | 7.240 (mean, n=10) | 0.714 (5/7) | 0.300 (3/10) |

## Invalid runs

- meridian/r1/t07: channel podcast is estimated without finite numbers
- meridian/r1/t08: result.json is missing
- meridian/r1/t11: result.json is missing
