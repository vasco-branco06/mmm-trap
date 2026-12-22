import json
import os
import signal
import subprocess
import sys
import tempfile
import time

import numpy as np
import pandas as pd

SEED = 20261221
CHANNELS = ["tv", "search", "social", "radio"]
CAP_SECONDS = 45 * 60
MARKER = "CHILD_RESULT "


def make_data(n_channels, n_weeks, seed=SEED):
    rng = np.random.default_rng(seed)
    t = np.arange(n_weeks)
    noise = np.zeros(n_weeks)
    for i in range(1, n_weeks):
        noise[i] = 0.6 * noise[i - 1] + rng.normal(0, 0.15)
    demand = 1 + 0.3 * np.sin(2 * np.pi * t / 52) + noise
    frame = {"date": pd.date_range("2022-01-03", periods=n_weeks, freq="W-MON"), "demand": demand}
    revenue = 1000 + 400 * demand + rng.normal(0, 50, n_weeks)
    for k, name in enumerate(CHANNELS[:n_channels]):
        coupling = [0.2, 0.8, 0.4, 0.1][k]
        spend = 100 * np.exp(rng.normal(0, 0.4, n_weeks)) * np.clip(1 + coupling * (demand - 1), 0.1, None)
        decay = [0.6, 0.1, 0.3, 0.4][k]
        adstock = np.zeros(n_weeks)
        for i in range(n_weeks):
            adstock[i] = (1 - decay) * spend[i] + (decay * adstock[i - 1] if i else 0)
        revenue += [300, 200, 150, 100][k] * adstock / (adstock + 100)
        frame[name] = spend
    frame["revenue"] = revenue
    return pd.DataFrame(frame), CHANNELS[:n_channels]


def tree_rss_kb(root):
    children = {}
    rss = {}
    for entry in os.listdir("/proc"):
        if not entry.isdigit():
            continue
        try:
            with open(f"/proc/{entry}/status") as handle:
                fields = dict(line.split(":", 1) for line in handle if ":" in line)
        except OSError:
            continue
        pid = int(entry)
        children.setdefault(int(fields["PPid"]), []).append(pid)
        rss[pid] = int(fields.get("VmRSS", "0 kB").split()[0])
    total = 0
    pending = [root]
    while pending:
        pid = pending.pop()
        total += rss.get(pid, 0)
        pending.extend(children.get(pid, []))
    return total


def measure(script, n_channels, n_weeks):
    cache = tempfile.mkdtemp(prefix="mmm-cache-")
    env = dict(
        os.environ,
        PYTHONDONTWRITEBYTECODE="1",
        PYTENSOR_FLAGS=f"base_compiledir={cache}/pytensor",
        NUMBA_CACHE_DIR=f"{cache}/numba",
        MPLCONFIGDIR=f"{cache}/matplotlib",
    )
    command = [sys.executable, script, "--child", str(n_channels), str(n_weeks)]
    peak = 0
    timed_out = False
    with tempfile.TemporaryFile("w+") as out:
        start = time.monotonic()
        child = subprocess.Popen(command, env=env, stdout=out, stderr=subprocess.STDOUT, start_new_session=True)
        while child.poll() is None:
            peak = max(peak, tree_rss_kb(child.pid))
            if time.monotonic() - start > CAP_SECONDS:
                timed_out = True
                os.killpg(child.pid, signal.SIGKILL)
                child.wait()
                break
            time.sleep(0.2)
        wall = time.monotonic() - start
        out.seek(0)
        lines = out.read().splitlines()
    result = {
        "channels": n_channels,
        "weeks": n_weeks,
        "wall_s": round(wall, 1),
        "peak_rss_mb": round(peak / 1024),
        "timed_out": timed_out,
        "returncode": child.returncode,
    }
    found = [line for line in lines if line.startswith(MARKER)]
    if found:
        result.update(json.loads(found[-1][len(MARKER):]))
    else:
        result["output_tail"] = lines[-30:]
    print(json.dumps(result), flush=True)


def run(script, fit):
    args = sys.argv[1:]
    if args[0] == "--child":
        print(MARKER + json.dumps(fit(int(args[1]), int(args[2]))), flush=True)
    else:
        measure(script, int(args[0]), int(args[1]))
