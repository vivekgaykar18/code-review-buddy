"""Locate the project root whether the command is run from the repo or not."""

from __future__ import annotations

from pathlib import Path


def project_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in (here.parents[2], Path.cwd()):
        if (candidate / "pyproject.toml").exists() and (candidate / "src").exists():
            return candidate
    return Path.cwd()


def data_path() -> Path:
    return project_root() / "data" / "snippets.csv"


def reports_dir() -> Path:
    return project_root() / "reports"


def artifact_path() -> Path:
    return Path(__file__).resolve().parent / "artifacts" / "model.joblib"
