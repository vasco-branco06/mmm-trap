# Spike: cost of one Bayesian MMM fit

Machine: WSL2, kernel 6.18.33.2, 8 cores, 15835 MB RAM, no GPU. Measured 2026-12-21, one fit at a time, one run per row, inside the Claude Code command sandbox.

| Library | Channels | Weeks | Wall clock (s) | Sampling call (s) | Peak RSS (MB) | Max r-hat | Divergences |
|---|---|---|---|---|---|---|---|
| Meridian 2.3.0 | 3 | 104 | 39.3 | 30.7 | 1261 | 1.0847 | not measured |
| Meridian 2.3.0 | 3 | 156 | 61.4 | 53.0 | 1273 | 1.0040 | not measured |
| Meridian 2.3.0 | 4 | 104 | 48.1 | 39.8 | 1273 | 1.0046 | not measured |
| Meridian 2.3.0 | 4 | 156 | 69.2 | 60.4 | 1265 | 1.0045 | not measured |
| PyMC-Marketing 1.6.0 | 3 | 104 | 25.3 | 22.0 | 664 | 1.0056 | 0 |
| PyMC-Marketing 1.6.0 | 3 | 156 | 27.1 | 23.8 | 673 | 1.0078 | 2 |
| PyMC-Marketing 1.6.0 | 4 | 104 | 26.1 | 22.8 | 668 | 1.0051 | 1 |
| PyMC-Marketing 1.6.0 | 4 | 156 | 27.9 | 24.9 | 678 | 1.0078 | 4 |

No fit reached the 45 minute cap.

## How it was measured

- Wall clock covers the whole fit process: imports, model build, compilation with an empty cache, sampling and r-hat.
- Peak RSS is the sum of resident memory over the fit's process tree, sampled every 0.2 s. Shorter spikes can be missed.
- Both models use `demand` as a control, a maximum adstock lag of 8 and default priors.
- Data is synthetic (`make_data.py`, seed 20261221).

## Sampler settings

- Meridian: `sample_posterior(n_chains=7, n_adapt=1000, n_burnin=500, n_keep=1000)`, the example in the Meridian "run model" user guide. The getting-started notebook uses 10 chains: not measured. `sample_prior` was not run.
- PyMC-Marketing: `nuts_sampler="nutpie"`, `target_accept=0.9` (from the library's MMM quick start), 4 chains, 1000 draws. Tuning steps were not set; a separate toy model with the same versions ran 400 per chain.
- Max r-hat: Meridian `Analyzer.rhat_summary()`; PyMC-Marketing `arviz.rhat` over the free random variables.

## Versions

Python 3.12.3. Full pins are in `setup.sh`.

- Meridian: google-meridian 2.3.0, tensorflow 2.21.0, tfp-nightly 0.26.0.dev20260130, numpy 2.3.5.
- PyMC-Marketing: pymc-marketing 1.6.0, pymc 6.4.0, pytensor 3.3.8, nutpie 0.16.11, numpy 2.5.5.

## What failed

- `pip install pymc-marketing` picked ArviZ 1.4.0 packages and `import` failed (`cannot import name 'compute_ecdf'`). Fixed by pinning `arviz`, `arviz-base`, `arviz-stats` and `arviz-plots` below 1.4.
- The first Meridian 3x104 run sampled but crashed while reading a version string in the script. The row above is the rerun.
- The sandbox does not allow writing to `~/.venvs`, so the fits ran from venvs under `$TMPDIR` on the same disk. `setup.sh` defaults to `~/.venvs`; it was later run there and both environments passed `pip check`.

## bubblewrap: no network, one writable directory

Verified in a normal WSL shell with bubblewrap 0.9.0: a write inside the directory succeeded, a write to the home directory failed with `Read-only file system`, and a TCP connection failed with `Network is unreachable`. It cannot be tested from inside the Claude Code command sandbox, which forbids new user namespaces.

```bash
bwrap --ro-bind / / --dev /dev --proc /proc --bind "$D" "$D" --unshare-net --die-with-parent --chdir "$D" sh -c 'touch ok'
```

`--ro-bind / /` leaves the whole filesystem readable, so the runner must also hide the repository and the truth files.
