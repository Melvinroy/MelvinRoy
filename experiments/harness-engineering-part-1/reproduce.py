"""Reproduce the archived pilot offline or prepare a clean workspace."""

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
ARCHIVE = HERE / "archive" / "2026-10-23-partial-run"
REFERENCE = HERE / "pilot-analysis"
SUMMARIES = ("summary.json", "summary_by_family.json")
PILOT_COUNT = 391
RUN_FILES = ("run.py", "scenarios.py", "analyze.py", "make_chart.py",
             "go.sh", "requirements.txt", "LICENSE")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def verify():
    with tempfile.TemporaryDirectory(prefix="harness-pilot-") as temp:
        work = Path(temp)
        (work / "raw").mkdir()
        raw = work / "raw" / "episodes.jsonl"
        shutil.copyfile(ARCHIVE / "raw" / raw.name, raw)
        shutil.copyfile(ARCHIVE / "analyze.py", work / "analyze.py")
        with raw.open(encoding="utf-8") as episodes:
            count = sum(1 for _ in episodes)
        if count != PILOT_COUNT:
            raise ValueError(f"Expected {PILOT_COUNT} pilot episodes, got {count}")
        subprocess.run(
            [sys.executable, "-X", "utf8", "analyze.py"],
            cwd=work, stdout=subprocess.DEVNULL, check=True,
        )
        for name in SUMMARIES:
            if read_json(work / name) != read_json(REFERENCE / name):
                raise ValueError(f"Regenerated output differs from the pilot-analysis reference: {name}")
    print(f"Verified {count} archived pilot episodes and both JSON summaries.")


def prepare(path):
    target = path.resolve()
    if target.is_relative_to(REPO):
        raise ValueError("Choose a fresh-run directory outside the repository")
    target.mkdir()
    for name in RUN_FILES:
        shutil.copy2(ARCHIVE / name, target / name)
    print(f"Prepared {target} (code only; no NVIDIA requests sent).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("verify", help="Verify archived results without network access")
    sub.add_parser("prepare", help="Copy code into a new, empty run location").add_argument(
        "directory", type=Path
    )
    args = parser.parse_args()
    try:
        if args.action == "verify":
            verify()
        else:
            prepare(args.directory)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"error: {exc}\n")


if __name__ == "__main__":
    main()
