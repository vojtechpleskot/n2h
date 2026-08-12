#!/usr/bin/env python3

# HOW TO RUN:
# ------------------------------
# source scripts/run.sh config fine
# python scripts/merge_histograms_in_slurm.py --run-script=scripts/run.sh --config=config --binning=fine
# python scripts/copy_uff_inputs.py /scratch/ucjf-atlas/plesv6am/n2huff/ --variable=qg --binning=fine

from __future__ import annotations

import argparse
import re
import shutil
import sys
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

PERIODS = ["run2", "run3", "20151617", "2018", "2022", "2023", "2024", "202223", "20222324", "2015161718"]
PROCESSES = [
    "gammaall",
    "gammah",
    "gammal",
    "mjh",
    "mjl",
    "ttbar",
    "ttbarl",
    "wmunu",
    "wmunu3j",
    "wmunul",
    "zmm",
    "zmmall",
    "zmml",
]

FF_WORKING_POINTS = ["Loose", "Medium", "Tight"]
FF_COMPONENTS_NOPILEUP = ["ffb", "ffg", "ffq"]
FF_COMPONENT_PILEUP = "ffp"
FFP_ONLY_PROCESSES = {"mjl", "zmml", "wmunul", "ttbarl", "gammal"}
NO_SYST_PROCESSES = {"gammaall", "gammah", "zmmall"}


@dataclass
class CheckResult:
    process: str
    period: str
    matched_dir: Path | None
    missing_directory: bool
    missing_uff_inputs: bool
    missing_required_files: list[str]
    optional_present_files: list[str]
    duplicate_matches: list[Path]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Check expected n2huff period/process directories and uff_inputs files."
        )
    )
    parser.add_argument("parent_dir", type=Path, help="Parent directory containing process/period directories.")
    parser.add_argument("--variable", default="qg", help='Token used in directory names after period (default: "qg").')
    parser.add_argument("--binning", default="fine", help='Token used in directory names after variable (default: "fine").')
    parser.add_argument(
        "--output-parent",
        type=Path,
        help="Output parent directory. Defaults to ./inputs_<datetime> in current working directory.",
    )
    parser.add_argument("--dry-run", action="store_true", help="Validate and print copy plan without writing output files.")
    return parser.parse_args()


def syst_tag_for_period(period: str) -> str:
    return "noTrig" if period in {"run2", "run3"} else "Trig"


def expected_required_files(process: str, period: str) -> list[str]:
    trig_tag = syst_tag_for_period(period)
    files = [
        f"nominal_{process}_Loose.yaml",
        f"nominal_{process}_Medium.yaml",
        f"nominal_{process}_Tight.yaml",
        f"nominal_{process}.yaml",
    ]
    if process in NO_SYST_PROCESSES:
        return files

    if process in FFP_ONLY_PROCESSES:
        for wp in FF_WORKING_POINTS:
            files.append(f"syst_{process}_{wp}_{trig_tag}_{FF_COMPONENT_PILEUP}.yaml")
        return files

    for wp in FF_WORKING_POINTS:
        for component in FF_COMPONENTS_NOPILEUP:
            files.append(f"syst_{process}_{wp}_{trig_tag}_{component}.yaml")
    return files


def expected_optional_files(process: str, period: str) -> list[str]:
    trig_tag = syst_tag_for_period(period)
    return [f"syst_{process}_{wp}_{trig_tag}_{FF_COMPONENT_PILEUP}.yaml" for wp in FF_WORKING_POINTS]


def should_copy_file(process: str, file_name: str) -> bool:
    if process not in FFP_ONLY_PROCESSES:
        return True
    blocked_pattern = re.compile(rf"^syst_{re.escape(process)}_.+_(ffb|ffg|ffq)\.yaml$")
    return blocked_pattern.match(file_name) is None


def find_matching_dirs(parent_dir: Path, process: str, period: str, qg: str, fine: str) -> list[Path]:
    pattern = re.compile(
        rf"^{re.escape(process)}_{re.escape(period)}(?:_trig)?_{re.escape(qg)}_{re.escape(fine)}$"
    )
    matches: list[Path] = []
    for child in parent_dir.iterdir():
        if child.is_dir() and pattern.match(child.name):
            matches.append(child)
    return sorted(matches)


def check_one(parent_dir: Path, process: str, period: str, variable: str, binning: str) -> CheckResult:
    matches = find_matching_dirs(parent_dir, process, period, variable, binning)
    if not matches:
        return CheckResult(
            process=process,
            period=period,
            matched_dir=None,
            missing_directory=True,
            missing_uff_inputs=False,
            missing_required_files=[],
            optional_present_files=[],
            duplicate_matches=[],
        )

    selected = matches[0]
    uff_inputs = selected / "uff_inputs"
    if not uff_inputs.is_dir():
        return CheckResult(
            process=process,
            period=period,
            matched_dir=selected,
            missing_directory=False,
            missing_uff_inputs=True,
            missing_required_files=[],
            optional_present_files=[],
            duplicate_matches=matches[1:],
        )

    required = expected_required_files(process, period)
    optional = [] if process in (FFP_ONLY_PROCESSES | NO_SYST_PROCESSES) else expected_optional_files(process, period)

    missing_required = [name for name in required if not (uff_inputs / name).is_file()]
    present_optional = [name for name in optional if (uff_inputs / name).is_file()]

    return CheckResult(
        process=process,
        period=period,
        matched_dir=selected,
        missing_directory=False,
        missing_uff_inputs=False,
        missing_required_files=missing_required,
        optional_present_files=present_optional,
        duplicate_matches=matches[1:],
    )


def main() -> int:
    args = parse_args()
    parent_dir = args.parent_dir.resolve()
    if not parent_dir.is_dir():
        print(f"ERROR: parent directory does not exist: {parent_dir}", file=sys.stderr)
        return 2

    output_parent = (
        args.output_parent.resolve()
        if args.output_parent
        else (Path.cwd() / f"inputs_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}")
    )

    results: list[CheckResult] = []
    for period in PERIODS:
        for process in PROCESSES:
            results.append(check_one(parent_dir, process, period, args.variable, args.binning))

    missing_any = False
    for result in results:
        label = f"{result.process}/{result.period}"
        if result.missing_directory:
            missing_any = True
            print(f"MISSING DIRECTORY: expected {result.process}_{result.period}[ _trig ]_{args.variable}_{args.binning}")
            continue

        if result.matched_dir is None:
            missing_any = True
            print(f"MISSING DIRECTORY: expected {result.process}_{result.period}[ _trig ]_{args.variable}_{args.binning}")
            continue

        if result.duplicate_matches:
            duplicates = ", ".join(path.name for path in result.duplicate_matches)
            print(f"WARNING: multiple matches for {label}; using {result.matched_dir.name}; ignoring {duplicates}")

        if result.missing_uff_inputs:
            missing_any = True
            print(f"MISSING DIRECTORY: {(result.matched_dir / 'uff_inputs')}")
            continue

        if result.missing_required_files:
            missing_any = True
            for file_name in result.missing_required_files:
                print(f"MISSING FILE: {(result.matched_dir / 'uff_inputs' / file_name)}")

    copied_total = 0
    for result in results:
        if result.matched_dir is None or result.missing_uff_inputs:
            continue
        source_dir = result.matched_dir / "uff_inputs"
        period_out = output_parent / result.period
        for source in sorted(source_dir.iterdir()):
            if not source.is_file():
                continue
            if not should_copy_file(result.process, source.name):
                continue
            target = period_out / source.name
            if args.dry_run:
                print(f"[DRY-RUN] COPY: {source} -> {target}")
            else:
                period_out.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target)
            copied_total += 1

    if args.dry_run:
        print(f"[DRY-RUN] Output folder would be: {output_parent}")
    else:
        print(f"Copied {copied_total} files into {output_parent}")

    if missing_any:
        print("Validation completed with missing items.")
        return 1

    print("Validation completed with all required items present.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BrokenPipeError:
        raise SystemExit(141) from None
