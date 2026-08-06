#!/usr/bin/env python3

# This script is run after producing the histograms with scripts/run.sh.
# It replaces rerunning scripts/run.sh, which would result in sequential merging of histograms, which is very slow.
# Instead, this script runs the merging commands in parallel using a Slurm job array.

# This script collects all the python commands from scripts/run.sh, expands the variables, and creates a slurm_commands.txt file containing them, one command per line.
# It also creates a slurm_array_launcher.sh script that runs the command corresponding to the Slurm array task ID.
# Finally, it submits a single Slurm job array with all the commands.

# HOW TO RUN:
# ------------------------------
# 1) Let's assume we ran:
#    source scripts/run.sh config fine
# 2) Then we can run this script to merge the histograms in parallel:
#    python scripts/merge_histograms_in_slurm.py --run-script=scripts/run.sh --config=config --binning=fine
# 3) The third step is to run scripts/copy_uff_inputs.py

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path


ASSIGNMENT_PATTERN = re.compile(r'^(?P<name>[A-Za-z_][A-Za-z0-9_]*)=(?P<quote>["\'])(?P<value>.*)(?P=quote)$')
VARIABLE_PATTERN = re.compile(r'\$(?:\{(?P<braced>[A-Za-z0-9_]+)\}|(?P<plain>[A-Za-z_][A-Za-z0-9_]*))')
REGION_PATTERN = re.compile(r"\bgeneral\.region=([^\s]+)")
RUN_DIR_PATTERN = re.compile(r"\bgeneral\.run_dir=([^\s]+)")
COMMANDS_FILE_NAME = "slurm_commands.txt"
LAUNCHER_FILE_NAME = "slurm_array_launcher.sh"


def parse_args() -> argparse.Namespace:
    script_dir = Path(__file__).resolve().parent
    repo_root = script_dir.parent
    default_logs = repo_root / "outputs" / "slurm" / datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    parser = argparse.ArgumentParser(
        description="Submit the python commands from scripts/run.sh as a single Slurm job array.",
    )
    parser.add_argument("--config", required=True, help="Value used as scripts/run.sh positional argument $1.")
    parser.add_argument("--binning", required=True, help="Value used as scripts/run.sh positional argument $2.")
    parser.add_argument(
        "--run-script",
        type=Path,
        default=script_dir / "run.sh",
        help="Path to the shell script containing the python commands.",
    )
    parser.add_argument(
        "--log-dir",
        type=Path,
        default=default_logs,
        help="Directory for Slurm stdout/stderr logs.",
    )
    parser.add_argument("--job-name-prefix", default="n2huff", help="Name used for the Slurm job array.")
    parser.add_argument("--partition", default="ucjf", help="Optional Slurm partition.")
    parser.add_argument("--account", help="Optional Slurm account.")
    parser.add_argument("--time", default="01:00:00", help="Optional Slurm wall time, for example 02:00:00.")
    parser.add_argument("--mem", default="4G", help="Optional Slurm memory request, for example 8G.")
    parser.add_argument("--cpus-per-task", default=1, type=int, help="Optional Slurm CPU request.")
    parser.add_argument("--dry-run", action="store_true", help="Print expanded commands and sbatch invocations without submitting jobs.")
    return parser.parse_args()


def load_run_script(path: Path) -> list[str]:
    if not path.is_file():
        raise FileNotFoundError(f"Run script not found: {path}")
    return path.read_text(encoding="utf-8").splitlines()


def parse_assignments(lines: list[str]) -> dict[str, str]:
    assignments: dict[str, str] = {}
    for line in lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        match = ASSIGNMENT_PATTERN.match(stripped)
        if match:
            assignments[match.group("name")] = match.group("value")
    return assignments


def expand_variables(text: str, variables: dict[str, str]) -> str:
    expanded = text
    for _ in range(10):
        updated = VARIABLE_PATTERN.sub(lambda match: variables.get(match.group("braced") or match.group("plain"), match.group(0)), expanded)
        if updated == expanded:
            return " ".join(updated.split())
        expanded = updated
    raise ValueError(f"Variable expansion did not converge for: {text}")


def extract_commands(lines: list[str], variables: dict[str, str]) -> list[str]:
    commands: list[str] = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("python "):
            commands.append(expand_variables(stripped, variables))
    return commands


def build_job_name(prefix: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "-", prefix).strip("-") or "n2huff"


def write_array_launcher(commands: list[str], repo_root: Path, log_dir: Path) -> Path:
    commands_file = log_dir / COMMANDS_FILE_NAME
    launcher_file = log_dir / LAUNCHER_FILE_NAME

    commands_file.write_text("\n".join(commands) + "\n", encoding="utf-8")
    launcher_file.write_text(
        "\n".join(
            [
                "#!/usr/bin/env bash",
                "set -euo pipefail",
                f'cd "{repo_root}"',
                f'commands_file="{commands_file}"',
                'task_id="${SLURM_ARRAY_TASK_ID:?SLURM_ARRAY_TASK_ID is not set}"',
                'command="$(sed -n "${task_id}p" "$commands_file")"',
                'if [[ -z "$command" ]]; then',
                '  echo "No command found for array task ${task_id}" >&2',
                '  exit 1',
                'fi',
                'echo "[task ${task_id}] ${command}"',
                'bash -lc "$command"',
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    launcher_file.chmod(0o755)
    return launcher_file


def build_sbatch_command(args: argparse.Namespace, launcher_file: Path, log_dir: Path, job_count: int) -> list[str]:
    job_name = build_job_name(args.job_name_prefix)
    sbatch_command = [
        "sbatch",
        "--parsable",
        f"--job-name={job_name}",
        f"--output={log_dir / '%x_%A_%a.out'}",
        f"--error={log_dir / '%x_%A_%a.err'}",
        f"--array=1-{job_count}",
    ]
    if args.partition:
        sbatch_command.append(f"--partition={args.partition}")
    if args.account:
        sbatch_command.append(f"--account={args.account}")
    if args.time:
        sbatch_command.append(f"--time={args.time}")
    if args.mem:
        sbatch_command.append(f"--mem={args.mem}")
    if args.cpus_per_task is not None:
        sbatch_command.append(f"--cpus-per-task={args.cpus_per_task}")
    sbatch_command.append(str(launcher_file))
    return sbatch_command


def submit_jobs(commands: list[str], args: argparse.Namespace, repo_root: Path, log_dir: Path) -> int:
    if args.dry_run:
        launcher_file = log_dir / LAUNCHER_FILE_NAME
        sbatch_command = build_sbatch_command(args, launcher_file, log_dir, len(commands))
        print(f"Prepared {len(commands)} commands for a single Slurm job array.")
        print(f"Commands file: {log_dir / COMMANDS_FILE_NAME}")
        print(f"Launcher script: {launcher_file}")
        for index, command in enumerate(commands, start=1):
            print(f"[{index:02d}] {command}")
        print(" ".join(sbatch_command))
        return 0

    launcher_file = write_array_launcher(commands, repo_root, log_dir)
    sbatch_command = build_sbatch_command(args, launcher_file, log_dir, len(commands))

    result = subprocess.run(sbatch_command, check=True, capture_output=True, text=True)
    job_id = result.stdout.strip()
    print(f"Submitted Slurm job array {job_id} with {len(commands)} tasks. Logs: {log_dir}")
    return 1


def main() -> int:
    args = parse_args()
    run_script = args.run_script.resolve()
    repo_root = run_script.parent.parent.resolve()
    log_dir = args.log_dir.resolve()

    lines = load_run_script(run_script)
    variables = parse_assignments(lines)
    variables.update({"1": args.config, "2": args.binning})
    commands = extract_commands(lines, variables)

    if not commands:
        raise RuntimeError(f"No python commands found in {run_script}")

    log_dir.mkdir(parents=True, exist_ok=True)
    submitted = submit_jobs(commands, args, repo_root, log_dir)

    if args.dry_run:
        return 0
    print(f"Submitted {submitted} Slurm job array(s). Logs: {log_dir}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BrokenPipeError:
        raise SystemExit(141) from None