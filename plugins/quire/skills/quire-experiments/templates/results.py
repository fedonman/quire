"""Results files: JSON with a metadata header.

Every file under results/ is a JSON object with two keys. `metadata` records
the script, the package versions, the parameters, the seeds, the date, the
machine, the repository commit, the wall-clock time and whatever a rerun needs
to reproduce the numbers exactly. `results` holds the numbers.

Copy this file into the experiment library (for example experiments/<lib>/results.py)
and set PACKAGES to the packages whose versions matter.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import platform
import subprocess
import time
from importlib import metadata as importlib_metadata
from pathlib import Path
from typing import Any

PACKAGES: tuple[str, ...] = ("numpy", "scipy", "matplotlib")
RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"


def package_versions() -> dict[str, str]:
    versions = {"python": platform.python_version()}
    for name in PACKAGES:
        try:
            versions[name] = importlib_metadata.version(name)
        except importlib_metadata.PackageNotFoundError:
            versions[name] = "not installed"
    return versions


def _cpu_model() -> str:
    try:
        with open("/proc/cpuinfo") as f:
            for line in f:
                if line.startswith("model name"):
                    return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def _git_commit() -> str | None:
    try:
        root = Path(__file__).resolve().parent.parent
        commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True,
                                text=True, check=True).stdout.strip()
        dirty = subprocess.run(["git", "status", "--porcelain", "--", "."], cwd=root,
                               capture_output=True, text=True, check=True).stdout.strip()
        return commit + ("+uncommitted" if dirty else "")
    except (OSError, subprocess.CalledProcessError):
        return None


def _artifact_commit(path: str) -> dict[str, str | None]:
    try:
        cwd = Path(path).resolve()
        commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=cwd, capture_output=True,
                                text=True, check=True).stdout.strip()
        remote = subprocess.run(["git", "remote", "get-url", "origin"], cwd=cwd, capture_output=True,
                                text=True).stdout.strip() or None
        dirty = subprocess.run(["git", "status", "--porcelain"], cwd=cwd, capture_output=True,
                               text=True, check=True).stdout.strip()
        return {"path": str(cwd), "remote": remote, "commit": commit + ("+uncommitted" if dirty else "")}
    except (OSError, subprocess.CalledProcessError):
        return {"path": path, "remote": None, "commit": None}


def make_metadata(script: str, parameters: dict[str, Any], seed: int | list[int] | None = None,
                  plan: str | None = None, artifacts: dict[str, str] | None = None) -> dict[str, Any]:
    """Start the header. `seed` is None when the experiment draws no random numbers.
    `artifacts` maps a name to the local checkout of a system under test that
    lives in its own repository; its remote and commit are recorded."""
    return {
        "script": script,
        "plan": plan,
        "packages": package_versions(),
        "parameters": parameters,
        "seed": seed,
        "date": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "machine": {"cpu": _cpu_model(), "logical_cpus": os.cpu_count(), "platform": platform.platform()},
        "repository_commit": _git_commit(),
        "artifacts": {name: _artifact_commit(path) for name, path in (artifacts or {}).items()},
        "replay": {},
        "_started": time.monotonic(),
    }


def write_results(name: str, metadata: dict[str, Any], results: Any) -> Path:
    """Write results/<name>.json. Put anything a rerun needs in metadata["replay"],
    such as the number of batches an adaptive stopping rule ran for each cell."""
    started = metadata.pop("_started", None)
    if started is not None:
        metadata["wall_clock_seconds"] = round(time.monotonic() - started, 3)
    RESULTS_DIR.mkdir(exist_ok=True)
    path = RESULTS_DIR / f"{name}.json"
    with open(path, "w") as f:
        json.dump({"metadata": metadata, "results": results}, f, indent=2, default=_to_builtin)
        f.write("\n")
    return path


def read_results(name: str) -> dict[str, Any]:
    with open(RESULTS_DIR / f"{name}.json") as f:
        return json.load(f)


def _to_builtin(value: Any) -> Any:
    if hasattr(value, "tolist"):
        return value.tolist()
    if isinstance(value, (set, frozenset, tuple)):
        return sorted(value) if isinstance(value, (set, frozenset)) else list(value)
    raise TypeError(f"cannot write {type(value).__name__} to JSON")
