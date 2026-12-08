# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6.0"]
# ///
"""Start a lab in its own folder, and check it when you are done.

    uv run labs/kit/lab.py start 2.1            a fresh folder 2.1/regtidy in the workspace
    uv run labs/kit/lab.py start 2.1 --discard  throw the old 2.1 folder away first
    uv run labs/kit/lab.py check 2.1            is the evidence of the lab there?
    uv run labs/kit/lab.py list                 the labs and their folders

The workspace is the folder regtidy-labs beside the course folder, or the folder named in the
environment variable REGTIDY_WS, or the one given with --ws. Every lab starts from a supplied
state (the library as the course has it at that point, written by the kit), so no lab depends on
your result of another lab. Each lab folder is a git repository whose first commit is the start.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import checks  # noqa: E402
from common import AFTER, FAKES, LABS, LIBRARY, SOLUTIONS, STARTS, copy_tree, default_workspace, git, remove  # noqa: E402

TITLES = {
    "1.1": "First tests for an untested cleaning function (part 1 of 3)",
    "1.2": "First tests for an untested cleaning function (part 2 of 3)",
    "1.3": "Addition: five reported defects, sorted by test level",
    "1.4": "First tests for an untested cleaning function (part 3 of 3)",
    "2.1": "Hunt seeded defects with partition and boundary cases (part 1 of 2)",
    "2.2": "Hunt seeded defects with partition and boundary cases (part 2 of 2)",
    "2.3": "Addition: one table of cases, one parametrised test",
    "2.4": "Addition: three bug reports, three regression tests",
    "3.1": "Isolate file, clock and network dependencies (part 1 of 2)",
    "3.2": "Isolate file, clock and network dependencies (part 2 of 2)",
    "3.3": "Review a peer's and an assistant's pull requests (part 1 of 2)",
    "3.4": "Review a peer's and an assistant's pull requests (part 2 of 2)",
    "4.1": "Package, document and install the library, with tests in CI (part 1 of 3)",
    "4.2": "Package, document and install the library, with tests in CI (part 2 of 3)",
    "4.3": "Package, document and install the library, with tests in CI (part 3 of 3)",
    "4.4": "Addition: a tagged release",
}

# branches a lab starts with besides main: (name, author, commit subject, day of the commit date)
BRANCHES = {
    "3.3": [("pr-a", ("Participant B", "participant-b@example.invalid"), "Add dedupe for repeated registrations", 4)],
    "3.4": [("pr-b", ("Participant C", "participant-c@example.invalid"),
             "Add a token setting and retries to fetch_results (assistant-drafted)", 5)],
    "4.3": [("seeded-regression", ("Participant B", "participant-b@example.invalid"),
             "Simplify the age category bands", 6)],
}

FAKES_FROM = "1.3"


def lab_key(lab: str) -> tuple[int, int]:
    day, session = lab.split(".")
    return int(day), int(session)


def build_start(lab: str, repo: Path) -> None:
    """Write the start state of a lab into repo: library, earlier labs' reference work, overlay."""
    copy_tree(LIBRARY, repo)
    for earlier in LABS:
        if lab_key(earlier) >= lab_key(lab):
            break
        copy_tree(SOLUTIONS / earlier.replace(".", "_"), repo)
        copy_tree(AFTER / earlier.replace(".", "_"), repo)
    if lab_key(lab) >= lab_key(FAKES_FROM):
        copy_tree(FAKES, repo / "tests" / "fakes")
        (repo / "tests" / "__init__.py").touch()
        (repo / "tests" / "fakes" / "__init__.py").touch()
    copy_tree(STARTS / lab.replace(".", "_"), repo)
    for stray in repo.rglob("__pycache__"):
        remove(stray)


def start(lab: str, ws: Path, discard: bool) -> Path:
    folder = ws / lab
    if folder.exists():
        if not discard:
            raise SystemExit(f"{folder} exists: finish it, or start again with --discard (your work there is lost)")
        remove(folder)
    repo = folder / "regtidy"
    repo.mkdir(parents=True)
    build_start(lab, repo)
    git(repo, "init", "--quiet")
    git(repo, "add", "-A")
    git(repo, "commit", "--quiet", "-m", f"Start of lab {lab}")
    for name, author, subject, day in BRANCHES.get(lab, []):
        git(repo, "checkout", "--quiet", "-b", name)
        branch_files = STARTS / lab.replace(".", "_") / f"_branch_{name}"
        for file in branch_files.rglob("*"):
            if file.is_file():
                rel = file.relative_to(branch_files)
                dest = repo / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(file.read_bytes())
        git(repo, "add", "-A")
        git(repo, "commit", "--quiet", "-m", subject, author=author, day=day)
        git(repo, "checkout", "--quiet", "main")
    print(f"lab {lab}: {TITLES[lab]}")
    print(f"started in {lab}/regtidy (relative to the workspace)")
    print(f"next:  cd \"{repo}\"   then   uv run pytest")
    return repo


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["start", "check", "list"])
    parser.add_argument("lab", nargs="?")
    parser.add_argument("--ws", type=Path, default=None, help="the workspace folder")
    parser.add_argument("--discard", action="store_true")
    args = parser.parse_args()
    ws = (args.ws or default_workspace()).resolve()
    if args.command == "list":
        for lab in LABS:
            mark = "started" if (ws / lab / "regtidy").exists() else ""
            print(f"{lab}  {TITLES[lab]:<80} {mark}")
        return 0
    if args.lab not in LABS:
        raise SystemExit(f"which lab? one of {', '.join(LABS)}")
    if args.command == "start":
        ws.mkdir(parents=True, exist_ok=True)
        start(args.lab, ws, args.discard)
        return 0
    repo = ws / args.lab / "regtidy"
    if not repo.exists():
        raise SystemExit(f"lab {args.lab} is not started: uv run labs/kit/lab.py start {args.lab}")
    print(f"checking lab {args.lab}: {TITLES[args.lab]}")
    passed = checks.CHECKS[args.lab](repo)
    print("PASS" if passed else "NOT DONE YET")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
