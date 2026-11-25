# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6.0"]
# ///
"""Run the reference solution of one lab, or of all of them, and the lab's own check.

    uv run labs/solutions/run.py 2.1
    uv run labs/solutions/run.py all
    uv run labs/solutions/run.py all --ws <folder>     keep the lab folders there

Each lab is started by the kit in a temporary workspace (or --ws), the files of
labs/solutions/<lab>/ are copied over the start, the lab's remaining steps are done (a build,
a tag), the work is committed as Participant A, and the check runs. PASS or FAIL per lab.
Lab 1.1 also runs its check on the untouched start, which must say NOT DONE YET.
"""

from __future__ import annotations

import argparse
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "kit"))

import checks  # noqa: E402
import lab as kit  # noqa: E402
from common import LABS, SOLUTIONS, copy_tree, git, remove, run, clean_env  # noqa: E402

PARTICIPANT = ("Participant A", "participant-a@example.invalid")


def extra_steps(lab: str, repo: Path) -> None:
    """Steps of a lab that are commands, not files."""
    steps = getattr(sys.modules[__name__], f"steps_{lab.replace('.', '_')}", None)
    if steps:
        steps(repo)


def solve(lab: str, ws: Path) -> bool:
    repo = kit.start(lab, ws, discard=True)
    copy_tree(SOLUTIONS / lab.replace(".", "_"), repo)
    extra_steps(lab, repo)
    git(repo, "add", "-A")
    git(repo, "commit", "--quiet", "--allow-empty", "-m", f"Reference work of lab {lab}", author=PARTICIPANT, day=9)
    after = getattr(sys.modules[__name__], f"after_commit_{lab.replace('.', '_')}", None)
    if after:
        after(repo)
    start = time.perf_counter()
    passed = checks.CHECKS[lab](repo)
    print(f"{'PASS' if passed else 'FAIL'}  lab {lab}  (check took {time.perf_counter() - start:.0f} s on this machine)")
    return passed


def untouched(lab: str, ws: Path) -> bool:
    repo = kit.start(lab, ws, discard=True)
    passed = checks.CHECKS[lab](repo)
    print(f"{'FAIL' if passed else 'PASS'}  lab {lab} untouched start is reported as not done")
    return not passed


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("lab")
    parser.add_argument("--ws", type=Path)
    args = parser.parse_args()
    labs = LABS if args.lab == "all" else [args.lab]
    labs = [lab for lab in labs if lab in checks.CHECKS]
    temporary = args.ws is None
    ws = args.ws or Path(tempfile.mkdtemp(prefix="regtidy-ws-"))
    ws.mkdir(parents=True, exist_ok=True)
    results = []
    try:
        for lab in labs:
            print(f"---- lab {lab}")
            if lab in UNTOUCHED:
                results.append(untouched(lab, ws))
            results.append(solve(lab, ws))
    finally:
        if temporary:
            remove(ws)
    print(f"{sum(results)} of {len(results)} runs passed")
    return 0 if all(results) else 1


UNTOUCHED = {"1.1", "2.1", "3.3", "4.2"}

if __name__ == "__main__":
    sys.exit(main())
