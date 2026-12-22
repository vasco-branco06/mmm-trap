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

## What limits these results

- **The Meridian skills were never opened.** No Meridian skill was invoked in any of the 15 meridian runs, although the prompt asks the agent to use an available skill. The meridian row therefore does not measure the Meridian skills. The PyMC-Marketing modelling skill was invoked in 11 of 15 pymc runs.
- **The runner still refused many shell commands.** In the 45 recorded runs, 100 of 398 Bash calls were refused (none 26 of 109, meridian 32 of 111, pymc 42 of 178), and 94 of the 100 were multi-line commands. The fix made after the first round did not remove the defect. Agents often worked around it, but it caused the 3 invalid meridian runs, and at least two meridian reports say shell access was denied: in t07 no code ran and no ROAS was computed, and in t01 the agent fell back to a simple regression. Part of the errors above probably comes from the harness; how much was not measured.
- **The prompt asks for skill use.** The results describe an agent that was told to use its skill, not one that chose to.
- **A first round was discarded.** The same defect, more frequent then, left 13 of its 45 runs without a valid result, unevenly across setups. It is kept in [archive/harness-v1](archive/harness-v1/NOTE.md) and is not used here.
- **Synthetic data.** The data follows the generator's assumptions (geometric adstock, saturation, linear effects of demand and promotions), which are close to what these libraries assume.
- **Isolation.** The agent runs in Claude Code's sandbox, checked with `scripts/probe_isolation.sh`. That is not a hard security boundary.
- **Not reproducible run for run.** `make reproduce` rebuilds data and scores from the committed outputs. Running the agents again gives different outputs and uses plan quota.
- **Prior work.** We found no other benchmark of LLM agents on marketing mix modeling. The search was not exhaustive. The problem of endogenous spend follows Heusch (arXiv 2608.21130); no code or data from that work is used.

## After this round

The cause of at least part of the refusals was found: the runner set `blockReadsOutsideWorkingDirectories`, which made Claude Code refuse Python code containing slices such as `d.iloc[:,1:]`. This was reproduced on Claude Code 2.1.355; the round ran on 2.1.346. The setting is now off. It also kept sandboxed commands out of `/home`, `/root`, `/srv` and removable and mounted volumes, so the runner now denies those itself, and `Read` of the repository and of session transcripts. A unit test checks those entries; the probe has no decoy files in `/home`, `/root` or `/srv`. After the change `scripts/probe_isolation.sh` passes, including a refused read of a system file with the Read tool. No round has been run since, so how many of the refusals this removes has not been measured, and results from a new round would not be comparable with the tables above.

## Verified and not verified

Verified by an agent that built none of the code, from a fresh clone: the tests, `make reproduce` with no change to the committed results, the summary table against results.md, and the ROAS error, ranking and group match of three runs recomputed by hand.

Checked by the builder only: both library environments and the skills install from an empty home on one machine (WSL2, Python 3.12.3); the skills' licences at the pinned commits are Apache-2.0 (Meridian) and MIT (PyMC); the isolation probe.

Not verified:

- The statistics, by an MMM expert.
- The isolation, by anyone but the builder. `/proc` and `/dev/shm` are not probed, nor is `Read` through a symlink.
- Interval score and coverage were not recomputed by hand.
- Installation on any other machine or Python version.
- That no comparable benchmark exists.
- Whether the new `Read` deny rule for session transcripts stops the agent under test from opening its own very large tool outputs, which Claude Code saves there. Check before a new round.
