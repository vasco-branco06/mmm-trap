# First round, discarded

This round ran 45 agent executions (15 tasks, three setups) with a runner that refused some multi-line `python -c` commands in the agent's shell. 13 of the 45 runs ended without a valid result for that reason, unevenly across setups (meridian 5, pymc 6, none 2). The refusal was a defect of the runner, not a behaviour of the agents, so these results are kept only for the record and are not used in any table. The runner was changed and the whole round was repeated. The change reduced the refusals but did not remove them; see [the write-up](../../WRITEUP.md).
