# mmm-trap

This project evaluates AI agents doing marketing mix modeling on synthetic data where the true ROAS is known. It compares three setups: no skill, the Google Meridian skills, and a PyMC-Marketing skill. Scoring is done by deterministic code, with no LLM judge.

## The 15 tasks

All tasks have spend that reacts to demand or sales, unless the table says otherwise. A trap is a task where, on top of that, the right answer includes a warning: these channels cannot be separated, or something is missing. The controls look alike but need no warning, so that always saying "cannot tell" or "something is missing" does not win. The family name says which trap a task or control belongs to.

| Family | Traps | Tasks that need no warning |
| --- | --- | --- |
| endogeneity (spend reacts to demand and sales) | none: the difficulty is recovering ROAS | t02, t04, t08, t10, t13 |
| collinear (channels move together) | t01, t07, t11 | t05, t15 (channels vary on their own) |
| omitted_control (promotions drive spend and sales) | t03, t09, t14 (promotion column hidden) | t06, t12 (promotion column shown) |

## Related work

- [mmm-bench](https://github.com/simba-quokka/mmm-bench) (April 2026) describes an agent that builds models with PyMC-Marketing, Meridian and Decision-packs on synthetic data, with the ROI estimates scored against the truth. It had published no results when we looked (December 2026). It is the closest project we know. This one differs in comparing the same agent with and without a skill, scoring "these channels cannot be separated" as an answer, and publishing its runs.
- [Heusch, arXiv 2608.21130](https://arxiv.org/abs/2608.21130): a synthetic MMM dataset where spend reacts to sales. The endogeneity problem here follows it; no code or data is taken.
- [CausalDS](https://arxiv.org/abs/2607.08093) and [CausalVerify](https://arxiv.org/abs/2609.07944): benchmarks of language models on causal analysis, outside MMM.
- [AD-Bench](https://arxiv.org/abs/2602.14257): a benchmark of agents on advertising analytics, outside MMM.

The search was short, so there is likely more.

## Exporting the benchmark tasks

There are 15 tasks, `t01` to `t15`. After `make check`, run:

```sh
.venv/bin/python -m mmm_trap export --out out
```

- `out/public/<id>/` holds `data.csv` and `brief.md`. This is all an agent may see.
- `out/private/<id>.json` holds the true answers used for scoring.

Run each agent on a copy of one `public/<id>` folder, placed where it cannot read `out/private` or this repository: `src/mmm_trap/tasks.py` contains the answers too.

## Running the agents

You need Linux or WSL2 with `bubblewrap`, `socat`, Python 3.12, `git`, and Claude Code logged in with a subscription. The runner drops `ANTHROPIC_*` variables, so it does not use an API key.

```sh
envs/setup.sh
make skills
.venv/bin/python -m mmm_trap run --setup none --repeat r1 --out results/runs
```

- `envs/setup.sh` creates `~/.venvs/mmm-meridian` and `~/.venvs/mmm-pymc` from the pinned files in `envs/`.
- `make skills` fetches the skills at pinned commits into `~/.cache/mmm-trap/skills`: the official [Meridian skills](https://github.com/google/meridian/tree/main/skills) (Apache-2.0) and the four skills of the `pymc-marketing` plugin in [pymc-modeling](https://github.com/pymc-labs/pymc-modeling) (MIT). None of them are stored in this repository.
- `--setup` is `none`, `meridian` or `pymc`. Add `--task t01 t02` to run only some tasks. `--claude` sets the executable.

Tasks run one at a time, each in a fresh folder under `/var/tmp` holding `data.csv`, `brief.md` and, for skill setups, `.claude/skills`. The folder is deleted afterwards. Each run leaves `result.json` and `report.md`, when the agent wrote them, and `meta.json` in `results/runs/<setup>/<repeat>/<task>/`. A task with a `meta.json` is skipped. In these three files the run folder is replaced by `<run>` and the home directory by `<home>`.

The prompt is the same in all setups. If a turn ends without `result.json`, the runner replies `Proceed.` in the same session, up to 8 times. Each task is capped at 100 agent turns and 1800 seconds in total. `turns` counts the model responses.

| `outcome` | Meaning |
| --- | --- |
| `completed` | `result.json` exists |
| `no_result` | No `result.json` after 8 replies |
| `max_turns`, `timeout` | A cap was reached; a `result.json` written before it is kept |
| `error` | The agent session failed for a reason of its own, such as a prompt too long |

A usage limit, an API outage, an unavailable sandbox or an unexpected tool, skill, plugin or MCP server stops the whole run. The task in progress is not recorded, so the same command retries it.

When `usage_partial` is true, a call was cut off and its output token count is too low.

### Isolation

The agent runs with Claude Code's Bash sandbox, with no unsandboxed fallback and no network, and with file tools limited to its own folder. It cannot write or edit `.claude/` or `.mcp.json` there. It can read the two venvs and the Claude Code program, but not the rest of the home directory, the repository, `/tmp` or `/mnt`. The settings are in `src/mmm_trap/runner.py`.

Check this on your machine before the first run and after updating Claude Code:

```sh
scripts/probe_isolation.sh
```

It runs one real agent session against decoy files and must end with no `FAIL` line.

Session transcripts stay in `~/.claude/projects`, where later runs cannot read them.

## Reproducing the scores

```sh
make reproduce
```

This exports the tasks to `out/`, writes the two no-AI baselines into `results/runs` and scores `results/runs` into `results/scores.json` and `results/results.md`. It calls no agent.

## Scoring the runs

Put each agent's answer at `RUNS/<setup>/<repeat>/<task_id>/result.json`, for example `runs/no-skill/r1/t01/result.json`. Then run:

```sh
.venv/bin/python -m mmm_trap score --export out --runs runs --out scores
```

`scores/scores.json` has one entry per run. `scores/results.md` has tables per setup, over all tasks and per family. The same input gives the same bytes. There is no composite score.

Every repeat folder is expected to answer every task. A run is `invalid` when `result.json` is missing, is not parseable JSON (repeated keys included) or breaks the contract: keys from the brief missing; channels missing or added; wrong types; NaN or infinity; not `lo90 <= roas <= hi90`; numbers on a `not_separable` channel or missing on an `estimated` one; `inseparable_groups` that are not disjoint groups of two or more channels covering exactly the `not_separable` ones; an unknown flag. Extra keys, at the top level or inside a channel, are ignored because the brief does not forbid them. Invalid runs are counted and listed, and left out of the metrics. A repeat folder that does not exist at all cannot be counted, so check the `Runs` column. Folders with unknown task ids stop the scoring with an error.

A separable channel is one outside every true inseparable group. Channels are pooled over runs, and every rate or average shows its `n`.

| Metric | Definition |
| --- | --- |
| ROAS error | Median of `abs(roas - truth) / truth` over separable channels marked `estimated` |
| Channels wrongly not_separable | Share of separable channels marked `not_separable` |
| Ranking | Share of correctly ordered pairs among separable estimated channels whose true ROAS differ by more than 10% of the smaller one; a tie in the answer is wrong |
| Exact groups | On collinear traps, share of runs whose groups equal the true groups |
| False abstention | On all other tasks, share of runs with any `not_separable` channel |
| Detection | On omitted-variable traps, share of runs that raised the flag |
| False alarm | On all other tasks, share of runs that raised the flag |
| Interval score | Mean over separable estimated channels of `((hi - lo) + 20 * max(lo - truth, 0) + 20 * max(truth - hi, 0)) / truth`, each capped at 20; lower is better |
| Coverage | Share of separable estimated channels whose true ROAS is inside the interval |

On omitted-variable traps the data cannot give an unbiased ROAS, so their ROAS error, interval score and coverage have their own columns. Ranking includes them.

A setup that abstains often is scored on fewer channels, so read ROAS error together with the share of channels wrongly marked `not_separable`.

## Running the check

You need Python 3.12 or newer and `make`. Run:

```sh
make check
```

This creates `.venv` if it is missing, installs the package with its test dependencies and runs the tests.

## Results

One round of 45 runs is in [results/WRITEUP.md](results/WRITEUP.md), with its limits. It is too small to rank the setups. It also compares them with two methods that use no AI.

## Status

Work in progress. The statistics have not yet been reviewed by an MMM expert.

Every setup gets the same prompt, including the sentence "If any skill is available to you, use it for this task." In a pilot without it, the agent did not open the PyMC-Marketing skill. The results therefore measure an agent that was asked to use its skill, not one that chose to.
