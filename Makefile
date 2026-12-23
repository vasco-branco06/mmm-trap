.PHONY: check skills reproduce venv

check: venv
	.venv/bin/python -m pytest

venv:
	test -x .venv/bin/python || python3 -m venv .venv
	.venv/bin/python -m pip install --quiet -e ".[test]"

skills: venv
	.venv/bin/python -m mmm_trap skills

reproduce: venv
	.venv/bin/python -m mmm_trap export --out out
	.venv/bin/python -m mmm_trap baselines --export out --out results/runs
	.venv/bin/python -m mmm_trap score --export out --runs results/runs --out results
