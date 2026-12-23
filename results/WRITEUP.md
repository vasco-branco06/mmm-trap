# Pilot results

One round: 15 tasks, three setups, one run per task and setup (45 runs), agent model claude-sonnet-5-5, Claude Code 2.1.346. The full tables are in [results.md](results.md) and can be rebuilt from the committed outputs with `make reproduce`.

**This round cannot say which setup is better.** There is one run per cell, the groups are small (3 trap tasks in each of the two trap families, and fewer when runs are invalid: the meridian figure for collinear traps rests on 1 task) and the statistics have not yet been reviewed by an MMM expert.

## What was measured

| Setup | Invalid runs | ROAS error (median) | Ranking | Exact groups, collinear traps | Omitted-variable traps detected | 90% interval coverage |
| --- | --- | --- | --- | --- | --- | --- |
| none | 0 of 15 | 0.512 (n=34) | 41/51 | 3/3 | 3/3 (1 false alarm in 12) | 15/34 |
| meridian | 3 of 15 | 0.532 (n=29) | 39/48 | 1/1 | 2/3 | 12/29 |
| pymc | 0 of 15 | 0.400 (n=34) | 36/51 | 3/3 | 1/3 | 20/34 |

ROAS error and coverage here exclude the omitted-variable traps, which [results.md](results.md) reports separately; ranking includes all tasks. Invalid runs are counted and are not part of the rates, so the meridian row rests on fewer runs. All 3 invalid meridian runs (t07, t08, t11) come from refused shell commands, so they are a harness failure and say nothing about the setup.

Stated 90% intervals contained the true ROAS in 41% to 59% of channels outside the omitted-variable traps, and in 30% to 40% inside them. In this round the agents' intervals were too narrow or their estimates too biased to be trusted as 90% intervals.

## Against two methods that use no AI

Both answer the same 15 tasks, are scored by the same code and are rebuilt by `make reproduce`. `baseline-breakeven` answers 1.0 for every channel without looking at the data. `baseline-regression` is a linear regression of revenue on the week's spend per channel, plus the demand index and the promotion column when the task has them, with no carry-over and no saturation. We chose them after a rough trial had shown about what they score.

| Method | Outside the omitted-variable traps | 90% interval of that figure | Tasks valid in every setup | Omitted-variable traps |
| --- | --- | --- | --- | --- |
| baseline-breakeven | 0.554 | 0.50 to 0.62 | 0.523 | 0.468 |
| baseline-regression | 0.654 | 0.58 to 0.73 | 0.682 | 0.562 |
| agent, no skill | 0.512 | 0.43 to 0.56 | 0.512 | 0.557 |
| agent, meridian | 0.532 (n=29) | 0.43 to 0.57 | 0.532 | 0.748 |
| agent, pymc | 0.400 | 0.34 to 0.54 | 0.411 | 0.741 |

All figures are median ROAS error; lower is better.

**The agents are not clearly better than answering 1.0 for everything.**

- On the omitted-variable traps, answering 1.0 had a lower error than all three agent setups, and the regression had a lower one than meridian and pymc.
- On the tasks that every setup answered, meridian (0.532) did worse than answering 1.0 (0.523).
- Outside the traps, the intervals of all three agent setups overlap that of answering 1.0.
- Against the regression the agents do better outside the traps. A stronger classical method, with carry-over and saturation, was not tested.

Answering 1.0 gets a ranking and a coverage of zero by construction: equal numbers rank nothing and its intervals have no width. Error is the only figure where it says anything.

The intervals come from resampling tasks (see [results.md](results.md)). They cover which tasks were drawn, not how much the same agent would differ on a second run.

## What limits these results

- **No Meridian skill was opened in this round.** None was invoked in any of the 15 meridian runs (the discarded first round did invoke `meridian_model_building`, on t01, t02 and t03), although the prompt asks the agent to use an available skill. The meridian row therefore does not measure the Meridian skills. The PyMC-Marketing modelling skill was invoked in 11 of 15 pymc runs.
- **The runner still refused many shell commands.** In the 45 recorded runs, 100 of 398 Bash calls were refused (none 26 of 109, meridian 32 of 111, pymc 42 of 178), and 94 of the 100 were multi-line commands. The fix made after the first round did not remove the defect. Agents often worked around it, but it caused the 3 invalid meridian runs, and at least two meridian reports say shell access was denied: in t07 no code ran and no ROAS was computed, and in t01 the agent fell back to a simple regression. Part of the errors above probably comes from the harness; how much was not measured.
- **The prompt asks for skill use.** The results describe an agent that was told to use its skill, not one that chose to.
- **A first round was discarded.** The same defect, more frequent then, left 13 of its 45 runs without a valid result, unevenly across setups. It is kept in [archive/harness-v1](archive/harness-v1/NOTE.md) and is not used here.
- **Synthetic data.** The data follows the generator's assumptions (geometric adstock, saturation, linear effects of demand and promotions), which are close to what these libraries assume.
- **Isolation.** The agent runs in Claude Code's sandbox, checked with `scripts/probe_isolation.sh`. That is not a hard security boundary.
- **Not reproducible run for run.** `make reproduce` rebuilds data and scores from the committed outputs. Running the agents again gives different outputs and uses plan quota.
- **Prior work** is listed in the [README](../README.md#related-work). At least one earlier project describes scoring an AI agent on marketing mix modeling against known truth, so we do not claim to be the first.

## After this round

The cause of at least part of the refusals was found: the runner set `blockReadsOutsideWorkingDirectories`, which made Claude Code refuse Python code containing slices such as `d.iloc[:,1:]`. This was reproduced on Claude Code 2.1.355; the round ran on 2.1.346. The setting is now off. It also kept sandboxed commands out of `/home`, `/root`, `/srv` and removable and mounted volumes, so the runner now denies those itself, and `Read` of the repository and of session transcripts. A unit test checks those entries; the probe has no decoy files in `/home`, `/root` or `/srv`. After the change `scripts/probe_isolation.sh` passes, including a refused read of a system file with the Read tool. No round has been run since, so how many of the refusals this removes has not been measured, and results from a new round would not be comparable with the tables above.

## Verified and not verified

Verified by an agent that built none of the code, from a fresh clone: the baseline code, the resampled intervals and the figures in the comparison above; and, for the first round, the tests, `make reproduce` with no change to the committed results, the summary table against results.md, and the ROAS error, ranking and group match of three runs recomputed by hand.

Checked by the builder only: both library environments and the skills install from an empty home on one machine (WSL2, Python 3.12.3); the skills' licences at the pinned commits are Apache-2.0 (Meridian) and MIT (PyMC); the isolation probe.

Not verified:

- The statistics, by an MMM expert.
- The isolation, by anyone but the builder. `/proc` and `/dev/shm` are not probed, nor is `Read` through a symlink.
- Interval score and coverage were not recomputed by hand.
- The related work beyond reading each project's description or abstract.
- Installation on any other machine or Python version.
- Whether the new `Read` deny rule for session transcripts stops the agent under test from opening its own very large tool outputs, which Claude Code saves there. Check before a new round.
