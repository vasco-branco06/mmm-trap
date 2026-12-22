import json
import sys
from pathlib import Path

import pytest

from mmm_trap import runner
from mmm_trap.scorer import score
from mmm_trap.tasks import TASKS, export

FAKE = r"""
import json, os, sys, time
from pathlib import Path

home = Path(__file__).resolve().parent
args = sys.argv[1:]
if args == ["--version"]:
    print("9.9.9 (Claude Code)")
    sys.exit(0)

log = home / "calls.jsonl"
number = len(log.read_text().splitlines()) if log.exists() else 0
call = {
    "args": args,
    "stdin": sys.stdin.read(),
    "cwd": os.getcwd(),
    "env": dict(os.environ),
    "files": sorted(str(p.relative_to(".")) for p in Path(".").rglob("*") if p.is_file()),
}
with log.open("a") as handle:
    handle.write(json.dumps(call) + "\n")

plan = json.loads((home / "plan.json").read_text())
step = plan["steps"][min(number, len(plan["steps"]) - 1)]


def emit(event):
    print(json.dumps(event), flush=True)


skills = []
for path in sorted(Path(".claude/skills").glob("*/SKILL.md")):
    skills.append(path.parent.name)
emit({
    "type": "system", "subtype": "init", "session_id": "session-1",
    "tools": args[args.index("--tools") + 1].split(","), "mcp_servers": [], "plugins": [],
    "model": args[args.index("--model") + 1], "permissionMode": args[args.index("--permission-mode") + 1],
    "skills": step.get("init_skills", skills),
})
for turn in range(step.get("turns", 1)):
    content = [{"type": "tool_use", "name": "Skill", "input": {"skill": name}} for name in step.get("invoke", [])]
    emit({
        "type": "assistant", "parent_tool_use_id": None,
        "message": {"id": f"message-{number}-{turn}", "content": content, "usage": {"input_tokens": 7, "output_tokens": 1}},
    })
for event in step.get("events", []):
    emit(event)
if "run" in step:
    exec(step["run"])
for name, text in step.get("write", {}).items():
    Path(name).write_text(text)
for name, target in step.get("link", {}).items():
    if not Path(name).is_symlink():
        Path(name).symlink_to(target)
time.sleep(step.get("sleep", 0))
if step.get("result", {}) is None:
    sys.exit(1)
emit({
    "type": "result", "subtype": "success", "is_error": False, "session_id": "session-1",
    "usage": {"input_tokens": 10, "output_tokens": 5, "cache_creation_input_tokens": 1, "cache_read_input_tokens": 2},
} | step.get("result", {}))
"""


@pytest.fixture
def bench(tmp_path):
    fake = tmp_path / "bin" / "claude"
    fake.parent.mkdir()
    fake.write_text(f"#!{sys.executable}\n{FAKE}")
    fake.chmod(0o755)
    for name in runner.VENVS:
        python = tmp_path / "venvs" / name / "bin" / "python"
        python.parent.mkdir(parents=True)
        python.touch()
    for setup, source in runner.SKILL_SOURCES.items():
        skill = runner.skills_folder(tmp_path / "cache", setup) / f"{setup}-skill"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text(f"---\nname: {setup}-skill\n---\n")
    (tmp_path / "work").mkdir()
    return Bench(tmp_path)


class Bench:
    def __init__(self, root: Path):
        self.root = root
        self.out = root / "runs"
        self.config = runner.Config(
            claude=str(root / "bin" / "claude"),
            venvs=root / "venvs",
            skills_cache=root / "cache",
            work_root=root / "work",
        )

    def plan(self, *steps):
        (self.root / "bin" / "plan.json").write_text(json.dumps({"steps": list(steps)}))

    def run(self, setup="none", tasks=("t01",), **changes):
        config = runner.Config(**{**self.config.__dict__, **changes})
        runner.run(config, setup, "r1", self.out, list(tasks))

    def calls(self):
        log = self.root / "bin" / "calls.jsonl"
        return [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []

    def meta(self, setup="none", task="t01"):
        return json.loads((self.out / setup / "r1" / task / "meta.json").read_text())


DONE = {"write": {"result.json": "{}", "report.md": "ok"}}


@pytest.mark.parametrize(
    "setup, skills",
    [("none", []), ("meridian", [".claude/skills/meridian-skill/SKILL.md"]), ("pymc", [".claude/skills/pymc-skill/SKILL.md"])],
)
def test_directory_contents_per_setup(bench, setup, skills):
    bench.plan(DONE)
    bench.run(setup)
    call = bench.calls()[0]
    assert call["files"] == sorted(skills + ["brief.md", "data.csv"])
    assert not Path(call["cwd"]).exists()
    assert not Path(call["cwd"]).is_relative_to(runner.REPOSITORY)
    folder = bench.out / setup / "r1" / "t01"
    assert sorted(p.name for p in folder.iterdir()) == ["meta.json", "report.md", "result.json"]
    expected = runner.SKILL_SOURCES[setup].commit if setup != "none" else None
    assert bench.meta(setup)["skill_commit"] == expected


def test_task_files_match_the_export(bench, tmp_path):
    export(tmp_path / "export")
    base = bench.root / "work" / "one"
    runner.prepare(bench.config, "none", TASKS[0], base)
    for name in ("data.csv", "brief.md"):
        assert (base / "work" / name).read_bytes() == (tmp_path / "export" / "public" / "t01" / name).read_bytes()


def test_meta_records_the_run(bench):
    bench.plan(DONE | {"turns": 3, "invoke": ["pymc-skill"]})
    bench.run("pymc")
    meta = bench.meta("pymc")
    assert meta["setup"] == "pymc"
    assert meta["task"] == "t01"
    assert meta["repeat"] == "r1"
    assert meta["model"] == "claude-sonnet-5-5"
    assert meta["cli_version"] == "9.9.9 (Claude Code)"
    assert meta["turns"] == 3
    assert meta["proceed_replies"] == 0
    assert meta["skills_invoked"] == ["pymc-skill"]
    assert meta["usage"] == {
        "input_tokens": 10,
        "output_tokens": 5,
        "cache_creation_input_tokens": 1,
        "cache_read_input_tokens": 2,
    }
    assert meta["usage_partial"] is False
    assert meta["outcome"] == "completed"
    assert meta["wall_seconds"] >= 0


def test_proceed_resumes_the_same_session_until_the_result_exists(bench):
    bench.plan({"turns": 2}, {"turns": 2}, DONE)
    bench.run()
    calls = bench.calls()
    assert [call["stdin"] for call in calls[1:]] == ["Proceed.", "Proceed."]
    assert "--session-id" in calls[0]["args"] and "--resume" not in calls[0]["args"]
    for call in calls[1:]:
        assert call["args"][call["args"].index("--resume") + 1] == "session-1"
        assert call["cwd"] == calls[0]["cwd"]
    assert [call["args"][call["args"].index("--max-turns") + 1] for call in calls] == ["100", "98", "96"]
    meta = bench.meta()
    assert meta["proceed_replies"] == 2
    assert meta["turns"] == 5
    assert meta["usage"]["input_tokens"] == 30
    assert meta["outcome"] == "completed"


def test_proceed_is_capped_at_eight(bench):
    bench.plan({})
    bench.run()
    assert len(bench.calls()) == 9
    assert bench.meta()["proceed_replies"] == 8
    assert bench.meta()["outcome"] == "no_result"


def test_turn_cap_covers_the_whole_task(bench):
    bench.plan({"turns": 60}, {"turns": 40, "result": {"subtype": "error_max_turns", "is_error": True}})
    bench.run()
    assert len(bench.calls()) == 2
    assert bench.meta()["turns"] == 100
    assert bench.meta()["outcome"] == "max_turns"


def test_timeout_is_recorded(bench):
    bench.plan({"sleep": 30})
    bench.run(max_seconds=1.0)
    meta = bench.meta()
    assert meta["outcome"] == "timeout"
    assert meta["usage_partial"] is True
    assert meta["usage"]["input_tokens"] == 7
    assert meta["wall_seconds"] < 10


def test_timeout_during_api_retries_stops_the_run(bench):
    bench.plan({"sleep": 30, "events": [{"type": "system", "subtype": "api_retry", "error": "overloaded"}]})
    with pytest.raises(runner.RunStopped):
        bench.run(max_seconds=1.0)
    assert not (bench.out / "none" / "r1" / "t01").exists()


@pytest.mark.parametrize(
    "step",
    [
        {"result": {"is_error": True, "api_error_status": 429, "terminal_reason": "api_error"}},
        {"result": {"is_error": True, "api_error_status": 529}},
        {"events": [{"type": "rate_limit_event", "rate_limit_info": {"status": "rejected"}}]},
        {"result": None},
        {"result": {"subtype": "error_during_execution", "is_error": True}},
    ],
)
def test_usage_limit_or_outage_stops_the_whole_run(bench, step):
    bench.plan(step)
    with pytest.raises(runner.RunStopped):
        bench.run(tasks=("t01", "t02"))
    assert len(bench.calls()) == 1
    assert not list(bench.out.rglob("meta.json"))
    assert not list((bench.root / "work").iterdir())


def test_agent_failure_is_recorded(bench):
    bench.plan({"result": {"is_error": True, "terminal_reason": "prompt_too_long"}})
    bench.run()
    assert bench.meta()["outcome"] == "error"


@pytest.mark.parametrize(
    "step",
    [
        {"init_skills": ["something-else"]},
        {"events": [{"type": "user", "message": {"content": [{"type": "tool_result", "is_error": True, "content": "Sandbox is required"}]}}]},
    ],
)
def test_broken_isolation_stops_the_run(bench, step):
    bench.plan(DONE | step)
    with pytest.raises(runner.RunStopped):
        bench.run()
    assert not list(bench.out.rglob("meta.json"))


def test_existing_meta_is_skipped(bench):
    folder = bench.out / "none" / "r1" / "t01"
    folder.mkdir(parents=True)
    (folder / "meta.json").write_text("kept")
    bench.plan(DONE)
    bench.run(tasks=("t01", "t02"))
    assert len(bench.calls()) == 1
    assert (folder / "meta.json").read_text() == "kept"
    assert bench.meta(task="t02")["outcome"] == "completed"


def test_folder_without_meta_is_redone(bench):
    folder = bench.out / "none" / "r1" / "t01"
    folder.mkdir(parents=True)
    (folder / "result.json").write_text("stale")
    bench.plan({})
    bench.run()
    assert not (folder / "result.json").exists()


def test_linked_result_is_not_copied(bench, tmp_path):
    secret = tmp_path / "secret"
    secret.write_text("secret")
    bench.plan({"link": {"result.json": str(secret)}})
    bench.run()
    assert not (bench.out / "none" / "r1" / "t01" / "result.json").exists()
    assert bench.meta()["outcome"] == "no_result"


def test_command_flags_and_environment(bench, monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "not-a-key")
    monkeypatch.setenv("CLAUDE_CODE_RETRY_WATCHDOG", "1")
    monkeypatch.setenv("SOME_SECRET", "not-a-secret")
    bench.plan(DONE)
    bench.run("meridian")
    call = bench.calls()[0]
    args, env = call["args"], call["env"]

    def value(flag):
        return args[args.index(flag) + 1]

    assert "-p" in args and "--bare" not in args
    assert "--strict-mcp-config" in args and "--verbose" in args
    assert value("--setting-sources") == "project"
    assert value("--model") == "claude-sonnet-5-5"
    assert value("--tools") == "Bash,Read,Write,Edit,Glob,Grep,Skill"
    assert value("--output-format") == "stream-json"
    assert value("--permission-mode") == "dontAsk"
    assert value("--permission-prompts") == "none"

    assert env["CLAUDE_CODE_DISABLE_AUTO_MEMORY"] == "1"
    assert env["ENABLE_CLAUDEAI_MCP_SERVERS"] == "false"
    assert not {"ANTHROPIC_API_KEY", "CLAUDE_CODE_RETRY_WATCHDOG", "SOME_SECRET"} & set(env)

    settings = json.loads(value("--settings"))
    work = call["cwd"]
    assert settings["disableBundledSkills"] is True
    assert settings["syncClaudeAiSkills"] is False
    assert settings["permissions"]["blockReadsOutsideWorkingDirectories"] is False
    assert settings["permissions"]["allow"] == ["Bash", f"Edit(/{work}/**)", "Skill(meridian-skill)"]
    sandbox = settings["sandbox"]
    assert sandbox["enabled"] and sandbox["failIfUnavailable"] and sandbox["autoAllowBashIfSandboxed"]
    assert sandbox["allowUnsandboxedCommands"] is False
    assert sandbox["network"]["allowedDomains"] == []
    assert sandbox["network"]["strictAllowlist"] is True
    denied = sandbox["filesystem"]["denyRead"]
    assert {"~/", "/mnt", "/tmp", "/var/tmp", str(runner.REPOSITORY)} <= set(denied)
    allowed = sandbox["filesystem"]["allowRead"]
    assert work in allowed
    for name in runner.VENVS:
        assert str(bench.root / "venvs" / name) in allowed
        assert str(bench.root / "venvs" / name) in sandbox["filesystem"]["denyWrite"]
        assert str(bench.root / "venvs" / name / "bin" / "python") in call["stdin"]
    assert "brief.md" in call["stdin"]


def test_prompt_is_identical_across_setups(bench):
    bench.plan(DONE)
    for setup in ("none", "meridian", "pymc"):
        bench.run(setup)
    assert len({call["stdin"] for call in bench.calls()}) == 1


def test_work_root_inside_the_repository_is_refused(bench):
    bench.plan(DONE)
    with pytest.raises(ValueError):
        bench.run(work_root=runner.REPOSITORY)


def test_layout_is_what_the_scorer_reads(bench, tmp_path):
    export(tmp_path / "export")
    bench.plan(DONE)
    bench.run()
    score(tmp_path / "export", bench.out, tmp_path / "scores")
    runs = json.loads((tmp_path / "scores" / "scores.json").read_text())["runs"]
    first = next(run for run in runs if run["task"] == "t01")
    assert (first["setup"], first["repeat"], first["reason"]) == ("none", "r1", "result has missing keys")


def test_blocks_ignores_events_whose_message_is_text():
    events = [
        {"type": "system", "subtype": "notice", "message": "plain text"},
        {"type": "assistant", "message": {"content": [{"type": "tool_use", "id": "a"}]}},
    ]
    assert [block["id"] for block in runner.blocks(events, "tool_use")] == ["a"]


@pytest.mark.parametrize(
    ("plugins", "skills", "isolated"),
    [
        ([{"name": "cc-plugin-verbs", "path": "builtin"}], ["design", "plugin-authoring", "mine"], True),
        ([{"name": "cc-plugin-verbs", "path": "/home/someone/plugin"}], ["mine"], False),
        ([], ["design", "stranger", "mine"], False),
        ([], ["design"], False),
    ],
)
def test_only_builtin_plugins_and_skills_are_tolerated(plugins, skills, isolated):
    init = {
        "type": "system",
        "subtype": "init",
        "tools": [],
        "mcp_servers": [],
        "plugins": plugins,
        "skills": skills,
        "permissionMode": "dontAsk",
        "model": runner.MODEL,
    }
    invocation = runner.Invocation([init], 0, "", False)
    if isolated:
        runner.check_isolation(invocation, ["mine"])
    else:
        with pytest.raises(runner.RunStopped):
            runner.check_isolation(invocation, ["mine"])


def test_skill_is_named_after_its_folder(tmp_path):
    skill = tmp_path / "meridian_budget_optimization"
    skill.mkdir()
    (skill / "SKILL.md").write_text("---\nname: meridian-budget-optimization\n---\n")
    assert runner.skill_names(tmp_path) == ["meridian_budget_optimization"]


def test_recorded_files_hold_no_local_paths(bench, monkeypatch):
    home = bench.root / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    leak = (
        "import json, os; from pathlib import Path; "
        "paths = [os.getcwd(), str(Path.cwd().parent / 'tmp'), os.environ['HOME'] + '/.venvs/x']; "
        "Path('result.json').write_text(json.dumps({'paths': paths})); "
        "Path('report.md').write_bytes(chr(10).join(paths).encode() + bytes([255]))"
    )
    bench.plan({"run": leak, "invoke": [f"{home}/skill"]})
    bench.run()
    folder = bench.out / "none" / "r1" / "t01"
    result = json.loads((folder / "result.json").read_text())
    assert result == {"paths": ["<run>/work", "<run>/tmp", "<home>/.venvs/x"]}
    assert (folder / "report.md").read_bytes() == b"<run>/work\n<run>/tmp\n<home>/.venvs/x\xff"
    assert bench.meta()["skills_invoked"] == ["<home>/skill"]


def test_agent_cannot_change_its_own_settings(bench):
    bench.plan(DONE)
    bench.run()
    call = bench.calls()[0]
    deny = json.loads(call["args"][call["args"].index("--settings") + 1])["permissions"]["deny"]
    work = call["cwd"]
    assert {f"Edit(/{work}/.claude/**)", f"Edit(/{work}/.mcp.json)"} <= set(deny)


def test_prompt_asks_for_an_available_skill_in_every_setup():
    assert "If any skill is available to you, use it for this task." in runner.PROMPT


def test_bash_is_approved_inside_the_sandbox_so_multiline_commands_are_not_refused():
    bench_settings = runner.settings(runner.Config(claude="claude"), Path("/var/tmp/mmm-trap-x"), "claude")
    assert "Bash" in bench_settings["permissions"]["allow"]
    assert bench_settings["sandbox"]["allowUnsandboxedCommands"] is False
    assert bench_settings["sandbox"]["failIfUnavailable"] is True


def test_answers_outside_the_run_folder_stay_denied_without_the_read_block():
    bench_settings = runner.settings(runner.Config(claude="claude"), Path("/var/tmp/mmm-trap-x"), "claude")
    denied = set(bench_settings["sandbox"]["filesystem"]["denyRead"])
    assert {"/home", "/root", "/srv", "/run/media", "/Users", "/Volumes"} <= denied
    assert {f"Read(/{runner.REPOSITORY}/**)", "Read(~/.claude/projects/**)"} <= set(bench_settings["permissions"]["deny"])
