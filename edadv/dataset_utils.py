#!/usr/bin/env python3
"""
HeatShield (TF-141) — Shared Dataset Resolution & Loading Utilities
====================================================================
Centralizes master CSV discovery, companion relational CSV resolution,
SHA-256 verification, and safe Pandas loading (`keep_default_na=False`)
so all EDADV scripts work consistently across repository layouts.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Dict

EXPECTED_MASTER_SHA256 = "b9e73ed10d0dc7c824063e7f1b868a95b11a435758f2ed940d63aa30f45e1b83"

MASTER_CANDIDATE_RELATIVE_PATHS = (
    Path("Datasets/datasets/Heat Shield Master Dataset.csv"),
    Path("Heat Shield Master Dataset.csv"),
    Path("Heat Shield Master Dataset(2).csv"),
    Path("Datasets/datasets/Heat Shield Master Dataset(2).csv"),
)

COMPANION_FILENAMES = {
    "locations": "Heat Shield Locations.csv",
    "weather": "Heat Shield Weather Data.csv",
    "surface": "Heat Shield Surface Observations.csv",
    "interventions": "Heat Shield Interventions.csv",
    "dictionary": "Heat Shield Dictionary.xlsx",
}


def get_repo_root(start: Path | None = None) -> Path:
    """Return the repository root containing `Datasets/` and `edadv/`."""
    if start is not None:
        return Path(start).resolve()
    return Path(__file__).resolve().parents[1]


def resolve_master_csv(explicit_path: str | Path | None = None, repo_root: Path | None = None) -> Path:
    """
    Resolve the canonical HeatShield master CSV path.

    Checks `explicit_path` first (falling back to repository candidates if a
    legacy filename like `Heat Shield Master Dataset(2).csv` is missing).
    """
    root = get_repo_root(repo_root)
    if explicit_path is not None:
        candidate = Path(explicit_path)
        if not candidate.is_absolute():
            candidate = (root / candidate).resolve()
        if candidate.is_file():
            return candidate

    for rel in MASTER_CANDIDATE_RELATIVE_PATHS:
        candidate = (root / rel).resolve()
        if candidate.is_file():
            return candidate

    searched = ", ".join(str(root / rel) for rel in MASTER_CANDIDATE_RELATIVE_PATHS)
    raise FileNotFoundError(f"Master CSV not found. Checked: {searched}")


def resolve_companion_datasets(repo_root: Path | None = None) -> Dict[str, Path]:
    """Return paths to the Excel dictionary and normalized companion CSVs."""
    root = get_repo_root(repo_root)
    datasets_dir = root / "Datasets" / "datasets"
    resolved: Dict[str, Path] = {}
    for key, filename in COMPANION_FILENAMES.items():
        path = (datasets_dir / filename).resolve()
        if path.is_file():
            resolved[key] = path
    return resolved


def compute_sha256(file_path: Path, chunk_size: int = 1024 * 1024) -> str:
    """Compute hex SHA-256 digest of `file_path` in streaming chunks."""
    digest = hashlib.sha256()
    with Path(file_path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_master_sha256(file_path: Path, expected: str = EXPECTED_MASTER_SHA256) -> str:
    """Verify `file_path` matches the audited master CSV SHA-256 digest."""
    actual = compute_sha256(file_path)
    if actual != expected:
        raise ValueError(
            f"SHA-256 mismatch for {file_path.name}: expected {expected}, got {actual}"
        )
    return actual


def load_master_dataframe(explicit_path: str | Path | None = None, repo_root: Path | None = None):
    """
    Load the master CSV with Pandas while preserving literal `'None'` strings
    in `cooling_infrastructure_type` (`keep_default_na=False`).
    """
    import pandas as pd

    csv_path = resolve_master_csv(explicit_path, repo_root=repo_root)
    return pd.read_csv(csv_path, keep_default_na=False)
