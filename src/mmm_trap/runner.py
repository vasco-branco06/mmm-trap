import json
import os
import shutil
import signal
import subprocess
import tempfile
import time
import uuid
from dataclasses import dataclass
from pathlib import Path

from mmm_trap.generator import generate
from mmm_trap.tasks import TASKS, Task, brief

MODEL = "claude-sonnet-5-5"
TOOLS = "Bash,Read,Write,Edit,Glob,Grep,Skill"
ALWAYS_PRESENT_TOOLS = {"EndConversation"}
BUILTIN_SKILLS = {"design", "doctor", "plugin-authoring"}
PROCEED = "Proceed."
SETUPS = ("none", "meridian", "pymc")
VENVS = ("mmm-meridian", "mmm-pymc")
REPOSITORY = Path(__file__).resolve().parents[2]
OUTPUTS = ("result.json", "report.md")
USAGE_KEYS = ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")
AGENT_FAILURES = {"prompt_too_long", "malformed_tool_use_exhausted", "rapid_refill_breaker", "image_error"}
INHERITED = (
    "PATH",
    "HOME",
    "USER",
    "LOGNAME",
    "SHELL",
    "LANG",
    "LANGUAGE",
    "LC_ALL",
    "LC_CTYPE",
    "TERM",
    "CLAUDE_CONFIG_DIR",
    "CLAUDE_CODE_OAUTH_TOKEN",
    "HTTP_PROXY",
    "HTTPS_PROXY",
    "NO_PROXY",
    "http_proxy",
    "https_proxy",
    "no_proxy",
    "NODE_EXTRA_CA_CERTS",
    "SSL_CERT_FILE",
)
PROMPT = (
    "Read brief.md in the current folder and do what it asks. "
    "Python with MMM libraries is available at {first} and {second}. "
    "If any skill is available to you, use it for this task. "
    "You cannot ask questions; finish on your own."
)


@dataclass(frozen=True)
class SkillSource:
    repository: str
    commit: str
    path: str


SKILL_SOURCES = {
    "meridian": SkillSource("https://github.com/google/meridian", "bd907b353b9d8847c4aa28bc25eaa69ed79a7e00", "skills"),
    "pymc": SkillSource(
        "https://github.com/pymc-labs/pymc-modeling",
        "79ec0bf60dfbfdea3f2e0953bf42333b91e1c6f8",
        "plugins/pymc-marketing/skills",
    ),
}


@dataclass(frozen=True)
class Config:
    claude: str = "claude"
    venvs: Path = Path.home() / ".venvs"
    skills_cache: Path = Path.home() / ".cache" / "mmm-trap" / "skills"
    work_root: Path = Path("/var/tmp")
    max_turns: int = 100
    max_seconds: float = 1800
    max_proceeds: int = 8


class RunStopped(Exception):
    pass


@dataclass
class Invocation:
    events: list
    returncode: int
    stderr: str
    timed_out: bool


def skills_folder(cache: Path, setup: str) -> Path:
    return cache / f"{setup}-{SKILL_SOURCES[setup].commit}"


def fetch_skills(cache: Path) -> None:
    cache.mkdir(parents=True, exist_ok=True)
    for setup, source in SKILL_SOURCES.items():
        target = skills_folder(cache, setup)
        if target.exists():
            continue
        with tempfile.TemporaryDirectory(dir=cache, prefix=".fetch-") as temporary:
            clone = Path(temporary) / "clone"
            for command in (
                ["git", "init", "--quiet", str(clone)],
                ["git", "-C", str(clone), "fetch", "--quiet", "--depth", "1", source.repository, source.commit],
                ["git", "-C", str(clone), "checkout", "--quiet", "--detach", source.commit],
            ):
                subprocess.run(command, check=True)
            staged = Path(temporary) / "skills"
            for skill in sorted((clone / source.path).iterdir()):
                if (skill / "SKILL.md").is_file():
                    shutil.copytree(skill, staged / skill.name)
            staged.rename(target)


def skill_names(folder: Path) -> list[str]:
    return [manifest.parent.name for manifest in sorted(folder.glob("*/SKILL.md"))]


def prepare(config: Config, setup: str, task: Task, base: Path) -> Path:
    work = base / "work"
    work.mkdir(parents=True)
    (base / "tmp").mkdir()
    visible, _ = generate(task.scenario)
    visible.to_csv(work / "data.csv", index=False, lineterminator="\n")
    (work / "brief.md").write_text(brief(task), encoding="utf-8", newline="\n")
    if setup in SKILL_SOURCES:
        shutil.copytree(skills_folder(config.skills_cache, setup), work / ".claude" / "skills")
    return work


def prompt(config: Config) -> str:
    first, second = (str(config.venvs / name / "bin" / "python") for name in VENVS)
    return PROMPT.format(first=first, second=second)


def settings(config: Config, base: Path, claude: str) -> dict:
    work, temporary = base / "work", base / "tmp"
    venvs = [str(config.venvs / name) for name in VENVS]
    skills = skill_names(work / ".claude" / "skills")
    return {
        "disableBundledSkills": True,
        "disableClaudeAiConnectors": True,
        "syncClaudeAiSkills": False,
        "syncClaudeAiPlugins": False,
        "disableAllHooks": True,
        "autoMemoryEnabled": False,
        "permissions": {
            "blockReadsOutsideWorkingDirectories": False,
            "blockWritesOutsideWorkingDirectories": True,
            "disableBypassPermissionsMode": "disable",
            "allow": ["Bash", f"Edit(/{work}/**)"] + [f"Skill({name})" for name in skills],
            "deny": [
                "WebFetch",
                "WebSearch",
                "Read(~/.claude/CLAUDE.md)",
                "Read(~/.claude/skills/**)",
                "Read(~/.claude/plugins/**)",
                "Read(~/.claude/rules/**)",
                "Read(~/.claude/agents/**)",
                "Read(~/.claude/commands/**)",
                "Read(~/.claude/projects/**)",
                f"Read(/{REPOSITORY}/**)",
                f"Edit(/{work}/.claude/**)",
                f"Edit(/{work}/.mcp.json)",
            ],
        },
        "sandbox": {
            "enabled": True,
            "failIfUnavailable": True,
            "autoAllowBashIfSandboxed": True,
            "allowUnsandboxedCommands": False,
            "enableWeakerNestedSandbox": False,
            "filesystem": {
                "denyRead": ["~/", "/home", "/root", "/srv", "/run/media", "/Users", "/Volumes", "/mnt", "/media", "/tmp", "/var/tmp", str(REPOSITORY)],
                "allowRead": [str(work), str(temporary), *venvs, claude],
                "allowWrite": [str(temporary)],
                "denyWrite": venvs,
            },
            "network": {
                "allowedDomains": [],
                "strictAllowlist": True,
                "allowAllUnixSockets": False,
                "allowLocalBinding": False,
            },
            "credentials": {"envVars": [{"name": "CLAUDE_CODE_OAUTH_TOKEN", "mode": "deny"}]},
        },
    }


def environment(base: Path) -> dict:
    temporary = base / "tmp"
    inherited = {name: os.environ[name] for name in INHERITED if name in os.environ}
    return inherited | {
        "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1",
        "ENABLE_CLAUDEAI_MCP_SERVERS": "false",
        "CLAUDE_CODE_DISABLE_CLAUDE_MDS": "1",
        "CLAUDE_CODE_DISABLE_BUNDLED_SKILLS": "1",
        "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS": "1",
        "DISABLE_DOCTOR_COMMAND": "1",
        "DISABLE_AUTOUPDATER": "1",
        "BASH_MAX_TIMEOUT_MS": "1800000",
        "CLAUDE_CODE_TMPDIR": str(temporary),
        "TMPDIR": str(temporary),
        "XDG_CACHE_HOME": str(temporary / "cache"),
        "MPLCONFIGDIR": str(temporary / "matplotlib"),
        "NUMBA_CACHE_DIR": str(temporary / "numba"),
        "PYTENSOR_FLAGS": f"base_compiledir={temporary / 'pytensor'}",
    }


def command(config: Config, base: Path, claude: str, session: list[str], turns: int) -> list[str]:
    return [
        claude,
        "-p",
        *session,
        "--model",
        MODEL,
        "--setting-sources",
        "project",
        "--strict-mcp-config",
        "--tools",
        TOOLS,
        "--permission-mode",
        "dontAsk",
        "--permission-prompts",
        "none",
        "--max-turns",
        str(turns),
        "--output-format",
        "stream-json",
        "--verbose",
        "--settings",
        json.dumps(settings(config, base, claude)),
    ]


def resolve_claude(name: str) -> str:
    found = shutil.which(name) or shutil.which(str(Path.home() / ".local" / "bin" / name))
    if not found:
        raise RunStopped(f"claude executable not found: {name}")
    return str(Path(found).resolve())


def cli_version(claude: str) -> str:
    return subprocess.run([claude, "--version"], capture_output=True, text=True, check=True).stdout.strip()


def descendants(root: int) -> list[int]:
    children = {}
    for stat in Path("/proc").glob("[0-9]*/stat"):
        try:
            parent = int(stat.read_text().rsplit(")", 1)[1].split()[1])
        except (OSError, IndexError, ValueError):
            continue
        children.setdefault(parent, []).append(int(stat.parent.name))
    found, pending = [], [root]
    while pending:
        for child in children.get(pending.pop(), []):
            found.append(child)
            pending.append(child)
    return found


def stop_process(process: subprocess.Popen) -> None:
    others = descendants(process.pid) if process.poll() is None else []
    for send, target in [(os.killpg, process.pid), *((os.kill, pid) for pid in others)]:
        try:
            send(target, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass
    process.wait()


def invoke(arguments: list[str], work: Path, env: dict, text: str, seconds: float) -> Invocation:
    for planted in (".claude/settings.json", ".claude/settings.local.json", ".mcp.json"):
        (work / planted).unlink(missing_ok=True)
    stream, errors = work.parent / "stream.jsonl", work.parent / "stderr.txt"
    timed_out = False
    with stream.open("wb") as out, errors.open("wb") as err:
        process = subprocess.Popen(
            arguments, cwd=work, env=env, stdin=subprocess.PIPE, stdout=out, stderr=err, start_new_session=True
        )
        try:
            process.communicate(text.encode(), timeout=seconds)
        except subprocess.TimeoutExpired:
            timed_out = True
        finally:
            stop_process(process)
    events = []
    for line in stream.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict):
            events.append(event)
    stderr = errors.read_text(encoding="utf-8", errors="replace")[-2000:]
    return Invocation(events, process.returncode, stderr, timed_out)


def blocks(events: list, kind: str) -> list[dict]:
    found = []
    for event in events:
        message = event.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        if isinstance(content, list):
            found += [block for block in content if isinstance(block, dict) and block.get("type") == kind]
    return found


def check_isolation(invocation: Invocation, expected_skills: list[str]) -> None:
    for result in blocks(invocation.events, "tool_result"):
        if result.get("is_error") and "Sandbox is required" in json.dumps(result.get("content")):
            raise RunStopped("the Bash sandbox is unavailable")
    inits = [e for e in invocation.events if e.get("type") == "system" and e.get("subtype") == "init"]
    if not inits:
        raise RunStopped(f"claude did not start a session: {invocation.stderr.strip()}")
    for init in inits:
        outside_plugins = [plugin for plugin in init.get("plugins") or [] if plugin.get("path") != "builtin"]
        skills = set(init.get("skills", [])) - (BUILTIN_SKILLS - set(expected_skills))
        problems = {
            "unexpected tools": sorted(set(init.get("tools", [])) - set(TOOLS.split(",")) - ALWAYS_PRESENT_TOOLS),
            "MCP servers": init.get("mcp_servers"),
            "plugins": outside_plugins,
            "skills differ from the staged ones": sorted(skills ^ set(expected_skills)),
        }
        if init.get("permissionMode") != "dontAsk":
            problems["permission mode"] = init.get("permissionMode")
        if not str(init.get("model", "")).startswith(MODEL):
            problems["model"] = init.get("model")
        found = {name: value for name, value in problems.items() if value}
        if found:
            raise RunStopped(f"the session is not isolated: {json.dumps(found)}")


def classify(invocation: Invocation) -> str:
    events = invocation.events
    if any(
        e.get("type") == "rate_limit_event" and e.get("rate_limit_info", {}).get("status") == "rejected" for e in events
    ):
        raise RunStopped("usage limit reached")
    if invocation.timed_out:
        progress = [
            e for e in events if e.get("type") in ("assistant", "user", "result") or e.get("subtype") == "api_retry"
        ]
        if progress and progress[-1].get("subtype") == "api_retry":
            raise RunStopped(f"API unavailable: {progress[-1].get('error')}")
        return "timeout"
    results = [e for e in events if e.get("type") == "result"]
    if not results:
        raise RunStopped(f"claude exited {invocation.returncode} without a result: {invocation.stderr.strip()}")
    result = results[-1]
    if result.get("subtype") == "error_max_turns":
        return "max_turns"
    if not result.get("is_error"):
        return "ok"
    if result.get("terminal_reason") in AGENT_FAILURES:
        return "error"
    detail = result.get("result") or result.get("errors") or result.get("terminal_reason")
    raise RunStopped(f"claude failed (API status {result.get('api_error_status')}): {detail}")


def is_output(path: Path) -> bool:
    return path.is_file() and not path.is_symlink()


def execute(config: Config, setup: str, task: Task, base: Path, claude: str) -> dict:
    work = prepare(config, setup, task, base)
    expected = skill_names(work / ".claude" / "skills")
    env = environment(base)
    session_id = str(uuid.uuid4())
    session = ["--session-id", session_id]
    text = prompt(config)
    usage = dict.fromkeys(USAGE_KEYS, 0)
    messages, invoked, proceeds, partial = set(), [], 0, False
    start = time.monotonic()
    while True:
        arguments = command(config, base, claude, session, config.max_turns - len(messages))
        invocation = invoke(arguments, work, env, text, max(config.max_seconds - (time.monotonic() - start), 0.1))
        check_isolation(invocation, expected)
        state = classify(invocation)

        steps = {}
        for event in invocation.events:
            if event.get("type") == "assistant" and not event.get("parent_tool_use_id"):
                message = event.get("message", {})
                steps[message.get("id")] = message.get("usage") or {}
        messages |= set(steps)
        for block in blocks(invocation.events, "tool_use"):
            name = block.get("input", {}).get("skill") if block.get("name") == "Skill" else None
            if name and name not in invoked:
                invoked.append(name)
        results = [e for e in invocation.events if e.get("type") == "result"]
        spent = [results[-1].get("usage") or {}] if results else list(steps.values())
        partial = partial or not results
        for entry in spent:
            for key in USAGE_KEYS:
                usage[key] += entry.get(key) or 0

        finished = is_output(work / "result.json")
        if state != "ok":
            outcome = state
        elif finished:
            outcome = "completed"
        elif len(messages) >= config.max_turns:
            outcome = "max_turns"
        elif time.monotonic() - start >= config.max_seconds:
            outcome = "timeout"
        elif proceeds >= config.max_proceeds:
            outcome = "no_result"
        else:
            proceeds += 1
            session = ["--resume", results[-1].get("session_id", session_id)]
            text = PROCEED
            continue
        return {
            "wall_seconds": round(time.monotonic() - start, 1),
            "turns": len(messages),
            "usage": usage,
            "usage_partial": partial,
            "proceed_replies": proceeds,
            "skills_invoked": invoked,
            "outcome": outcome,
        }


def check_requirements(config: Config, setup: str) -> None:
    for name in VENVS:
        python = config.venvs / name / "bin" / "python"
        if not python.exists():
            raise RunStopped(f"missing {python}; run envs/setup.sh")
    if setup in SKILL_SOURCES and not skills_folder(config.skills_cache, setup).is_dir():
        raise RunStopped("skills are not fetched; run make skills")
    root = config.work_root.resolve()
    if root.is_relative_to(REPOSITORY) or root.is_relative_to(Path.home()):
        raise ValueError("the work folder must be outside the repository and the home directory")


def run(config: Config, setup: str, repeat: str, out: Path, task_ids: list[str] | None = None) -> None:
    if setup not in SETUPS:
        raise ValueError(f"unknown setup: {setup}")
    if not repeat or repeat.startswith(".") or Path(repeat).name != repeat:
        raise ValueError(f"bad repeat name: {repeat}")
    known = {task.id: task for task in TASKS}
    unknown = [task_id for task_id in task_ids or [] if task_id not in known]
    if unknown:
        raise ValueError(f"unknown tasks: {', '.join(unknown)}")
    check_requirements(config, setup)
    claude = resolve_claude(config.claude)
    version = cli_version(claude)
    folder = out / setup / repeat
    for task_id in task_ids or list(known):
        target = folder / task_id
        if (target / "meta.json").exists():
            print(f"{setup}/{repeat}/{task_id}: already done", flush=True)
            continue
        base = Path(tempfile.mkdtemp(prefix="mmm-trap-", dir=config.work_root.resolve()))
        try:
            measured = execute(config, setup, known[task_id], base, claude)
            meta = {
                "setup": setup,
                "task": task_id,
                "repeat": repeat,
                "model": MODEL,
                "cli_version": version,
                "skill_commit": SKILL_SOURCES[setup].commit if setup in SKILL_SOURCES else None,
                **measured,
            }
            record(base, target, meta)
        finally:
            shutil.rmtree(base, ignore_errors=True)
        print(f"{setup}/{repeat}/{task_id}: {meta['outcome']}", flush=True)


def scrub(data: bytes, base: Path) -> bytes:
    for folder, placeholder in ((base, b"<run>"), (Path.home(), b"<home>")):
        for path in (str(folder), str(folder.resolve())):
            escaped = json.dumps(path)[1:-1]
            for form in (path, escaped, escaped.replace("/", "\\/")):
                data = data.replace(form.encode(), placeholder)
    return data


def record(base: Path, target: Path, meta: dict) -> None:
    work = base / "work"
    partial = target.with_name(f".{target.name}.partial")
    shutil.rmtree(partial, ignore_errors=True)
    partial.mkdir(parents=True)
    for name in OUTPUTS:
        if is_output(work / name):
            (partial / name).write_bytes(scrub((work / name).read_bytes(), base))
    (partial / "meta.json").write_bytes(scrub((json.dumps(meta, indent=2) + "\n").encode(), base))
    shutil.rmtree(target, ignore_errors=True)
    partial.rename(target)
