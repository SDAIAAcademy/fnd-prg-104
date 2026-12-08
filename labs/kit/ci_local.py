# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6.0"]
# ///
"""Run a CI workflow on this computer, the way a CI service would: on a clean checkout.

    uv run labs/kit/ci_local.py ../regtidy-labs/4.3/regtidy                    main
    uv run labs/kit/ci_local.py ../regtidy-labs/4.3/regtidy --ref seeded-regression

The workflow is the one committed on main (.github/workflows/tests.yml; --workflow-from names
another branch), so a branch cut before the workflow existed is still checked with it, much as a
pull request into main is. The code is a fresh clone of the commit named by --ref, with no .venv,
no caches and no uncommitted files. Steps run in order and the job stops at the first failing
step, as on a CI service; a job that runs no command fails, since it checked nothing:

- "uses: actions/checkout@..."  is the fresh clone;
- "uses: astral-sh/setup-uv@..." is the uv already on this computer;
- "run:" steps run in the clone, one line at a time.

This is a stand-in for a hosted service (GitHub Actions, Forgejo Actions, GitLab CI), which runs
the same file on its own machines; it does not use containers, matrices or secrets.

It is not a sandbox. Each "run:" line goes to this computer's shell (cmd on Windows, sh elsewhere)
with your own permissions, as if you typed it in the clone: run it only on a workflow you wrote
or have read. The clone is made in a folder beside the lab's repository and removed afterwards.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import clean_env, remove, scratch_dir  # noqa: E402


def load(text: str) -> dict:
    data = yaml.safe_load(text) or {}
    if True in data and "on" not in data:  # YAML 1.1 reads the key "on" as true
        data["on"] = data.pop(True)
    return data


def run_job(clone: Path, name: str, job: dict) -> bool:
    print(f"== job {name}")
    commands = 0
    for number, step in enumerate(job.get("steps") or [], 1):
        title = step.get("name") or step.get("uses") or str(step.get("run", "")).splitlines()[0]
        print(f"-- step {number}: {title}")
        if "uses" in step:
            action = str(step["uses"])
            if action.startswith("actions/checkout"):
                print(f"   (the local runner's fresh clone: {clone.name})")
            elif action.startswith("astral-sh/setup-uv"):
                print(f"   (the uv on this computer: {shutil.which('uv')})")
            else:
                print(f"   the local runner cannot run {action}; a hosted service would")
                return False
            continue
        for line in str(step.get("run", "")).splitlines():
            if not line.strip():
                continue
            print(f"   $ {line}")
            commands += 1
            done = subprocess.run(line, cwd=clone, shell=True, env=clean_env(), capture_output=True,
                                  text=True, encoding="utf-8", errors="replace")
            output = (done.stdout + done.stderr).rstrip()
            if output:
                print("\n".join("   " + text for text in output.splitlines()))
            if done.returncode != 0:
                print(f"   exit code {done.returncode}: the step failed")
                return False
    if commands == 0:
        print("   the job ran no command, so it checked nothing: that is not a pass")
        return False
    return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("repo", type=Path, help="the lab folder (a git repository)")
    parser.add_argument("--ref", default="main", help="the branch, tag or commit to check out")
    parser.add_argument("--workflow", default=".github/workflows/tests.yml")
    parser.add_argument("--workflow-from", default="main", help="the branch whose committed workflow is run")
    args = parser.parse_args(argv)
    repo = args.repo.resolve()
    shown = subprocess.run(["git", "show", f"{args.workflow_from}:{args.workflow}"], cwd=repo, env=clean_env(),
                           capture_output=True, text=True, encoding="utf-8")
    if shown.returncode != 0:
        print(f"no workflow {args.workflow} committed on {args.workflow_from}: commit it there first")
        return 2
    data = load(shown.stdout)
    jobs = data.get("jobs") or {}
    if not jobs:
        print("the workflow has no jobs")
        return 2
    commit = subprocess.run(["git", "rev-parse", "--verify", "--quiet", f"{args.ref}^{{commit}}"], cwd=repo,
                            env=clean_env(), capture_output=True, text=True).stdout.strip()
    if not commit:
        print(f"no commit called {args.ref} in {repo.name}")
        return 2
    clone = scratch_dir(repo, "ci-local-")
    try:
        subprocess.run(["git", "clone", "--quiet", "--no-checkout", str(repo), str(clone / "repo")], check=True,
                       env=clean_env())
        subprocess.run(["git", "-c", "advice.detachedHead=false", "checkout", "--quiet", commit],
                       cwd=clone / "repo", env=clean_env(), check=True)
        head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=clone / "repo", capture_output=True,
                              text=True).stdout.strip()
        print(f"workflow {args.workflow} on {args.ref} ({head}), triggers: {', '.join(map(str, data.get('on') or []))}")
        passed = all(run_job(clone / "repo", name, job) for name, job in jobs.items())
    finally:
        remove(clone)
    print("RESULT: passed" if passed else "RESULT: FAILED")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
