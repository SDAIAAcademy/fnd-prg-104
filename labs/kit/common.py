"""Shared helpers of the lab kit: building lab folders, running git, uv and pytest."""

from __future__ import annotations

import os
import shutil
import stat
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

KIT = Path(__file__).resolve().parent
LABS_DIR = KIT.parent
LIBRARY = KIT / "library"
STARTS = KIT / "start"
AFTER = KIT / "after"
FAKES = KIT / "fakes"
SOLUTIONS = LABS_DIR / "solutions"

LABS = ["1.1", "1.2", "1.3", "1.4", "2.1", "2.2", "2.3", "2.4",
        "3.1", "3.2", "3.3", "3.4", "4.1", "4.2", "4.3", "4.4"]

KIT_AUTHOR = ("Course Kit", "kit@example.invalid")
WINDOWS = os.name == "nt"


def clean_env(extra: dict | None = None) -> dict:
    """The environment for child processes: no inherited virtual environment."""
    env = {k: v for k, v in os.environ.items() if k not in ("VIRTUAL_ENV", "UV_PROJECT_ENVIRONMENT", "PYTHONPATH")}
    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    if extra:
        env.update(extra)
    return env


def run(args: list[str], cwd: Path, env: dict | None = None, check: bool = False, timeout: int = 600) -> subprocess.CompletedProcess:
    done = subprocess.run(args, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                          env=env or clean_env(), timeout=timeout)
    if check and done.returncode != 0:
        raise SystemExit(f"failed: {' '.join(args)}\n{done.stdout}{done.stderr}")
    return done


def kit_date(day: int = 2) -> str:
    """A fixed commit date, so commit ids are the same on every machine."""
    return datetime(2026, 11, day, 6, 0, tzinfo=timezone.utc).isoformat()


def git(cwd: Path, *args: str, author: tuple[str, str] = KIT_AUTHOR, day: int = 2, check: bool = True) -> str:
    name, email = author
    env = clean_env({
        "GIT_AUTHOR_NAME": name, "GIT_AUTHOR_EMAIL": email, "GIT_COMMITTER_NAME": name,
        "GIT_COMMITTER_EMAIL": email, "GIT_AUTHOR_DATE": kit_date(day), "GIT_COMMITTER_DATE": kit_date(day),
    })
    return run(["git", "-c", "init.defaultBranch=main", "-c", "core.autocrlf=false", "-c", "commit.gpgsign=false",
                "-c", "tag.gpgsign=false", *args], cwd, env=env, check=check).stdout.strip()


def remove(path: Path) -> None:
    if path.exists():
        shutil.rmtree(path, onerror=lambda f, p, _: (os.chmod(p, stat.S_IWRITE), f(p)))


def copy_tree(source: Path, target: Path) -> None:
    """Copy every file of source over target; a file named gitignore becomes .gitignore."""
    if not source.exists():
        return
    for file in source.rglob("*"):
        if file.is_dir() or "__pycache__" in file.parts or file.name.startswith("_branch"):
            continue
        rel = file.relative_to(source)
        if any(part.startswith("_branch") for part in rel.parts):
            continue
        name = ".gitignore" if rel.name == "gitignore" else rel.name
        dest = target / rel.parent / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(file, dest)


def venv_python(repo: Path) -> Path:
    return repo / ".venv" / ("Scripts/python.exe" if WINDOWS else "bin/python")


def sync(repo: Path) -> None:
    """Create or update the lab folder's own environment from its lock file."""
    run(["uv", "sync", "--quiet"], repo, check=True)


def pytest_in(folder: Path, python: Path, *args: str) -> tuple[int, str, float]:
    """Run pytest with a given interpreter in a folder; return the exit code, output and seconds."""
    start = time.perf_counter()
    done = run([str(python), "-m", "pytest", "-q", "-p", "no:cacheprovider", *args], folder)
    return done.returncode, done.stdout + done.stderr, time.perf_counter() - start


def scratch_dir(repo: Path, prefix: str) -> Path:
    """A throw-away folder beside a lab's repository (inside the workspace, outside the
    repository), so the kit writes nothing outside the workspace. The caller removes it."""
    return Path(tempfile.mkdtemp(prefix=prefix, dir=repo.resolve().parent))


def copy_repo(repo: Path) -> Path:
    """A throw-away copy of a lab folder without its environment, for trying broken copies."""
    target = scratch_dir(repo, "regtidy-check-")
    for item in repo.iterdir():
        if item.name in (".venv", ".git", "dist", ".pytest_cache", "__pycache__"):
            continue
        if item.is_dir():
            shutil.copytree(item, target / item.name, ignore=shutil.ignore_patterns("__pycache__"))
        else:
            shutil.copyfile(item, target / item.name)
    return target


QUIET = [False]


def say(ok: bool, text: str) -> bool:
    if not QUIET[0]:
        print(("  ok    " if ok else "  MISS  ") + text)
    return ok


def sibling(repo: Path, lab: str) -> Path:
    """The repository of another lab in the same workspace (it may not exist)."""
    return repo.resolve().parent.parent / lab / "regtidy"


def default_workspace() -> Path:
    env = os.environ.get("REGTIDY_WS")
    if env:
        return Path(env)
    return LABS_DIR.parent.parent / "regtidy-labs"


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
