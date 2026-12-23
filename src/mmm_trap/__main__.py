import argparse
import sys
from pathlib import Path

from mmm_trap import baselines, runner
from mmm_trap.scorer import score
from mmm_trap.tasks import export


def main() -> None:
    parser = argparse.ArgumentParser(prog="python -m mmm_trap")
    commands = parser.add_subparsers(dest="command", required=True)
    export_parser = commands.add_parser("export", help="write the benchmark tasks")
    export_parser.add_argument("--out", type=Path, required=True)
    baselines_parser = commands.add_parser("baselines", help="answer the tasks with two methods that use no AI")
    baselines_parser.add_argument("--export", type=Path, required=True)
    baselines_parser.add_argument("--out", type=Path, required=True)
    score_parser = commands.add_parser("score", help="score agent results against the true answers")
    score_parser.add_argument("--export", type=Path, required=True)
    score_parser.add_argument("--runs", type=Path, required=True)
    score_parser.add_argument("--out", type=Path, required=True)
    run_parser = commands.add_parser("run", help="run a headless agent on the tasks")
    run_parser.add_argument("--setup", choices=runner.SETUPS, required=True)
    run_parser.add_argument("--repeat", required=True)
    run_parser.add_argument("--out", type=Path, required=True)
    run_parser.add_argument("--task", nargs="+", action="extend")
    run_parser.add_argument("--claude", default=runner.Config.claude)
    commands.add_parser("skills", help="fetch the pinned skills")
    arguments = parser.parse_args()
    if arguments.command == "export":
        export(arguments.out)
    elif arguments.command == "baselines":
        baselines.write(arguments.export, arguments.out)
    elif arguments.command == "skills":
        runner.fetch_skills(runner.Config.skills_cache)
    elif arguments.command == "run":
        config = runner.Config(claude=arguments.claude)
        try:
            runner.run(config, arguments.setup, arguments.repeat, arguments.out, arguments.task)
        except runner.RunStopped as error:
            sys.exit(f"run stopped, nothing recorded for the current task: {error}")
    else:
        score(arguments.export, arguments.runs, arguments.out)


if __name__ == "__main__":
    main()
