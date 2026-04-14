from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml


def _resolve_sidecars_root() -> Path:
    """Resolve sibling sidecar directory from this repository root."""
    repo_root = Path(__file__).resolve().parents[2]
    candidates = [
        repo_root / ".." / "ddi-dataset-model" / "sidecars",
        repo_root / ".." / "XNAT" / "ddi-dataset-model" / "sidecars",
    ]
    for candidate in candidates:
        if candidate.resolve().exists():
            return candidate

    return candidates[0]


def load_sidecars() -> list[dict[str, Any]]:
    """Load all sidecar YAML files under the sibling sidecars directory."""
    sidecars_root = _resolve_sidecars_root().resolve()
    if not sidecars_root.exists():
        raise FileNotFoundError(f"Sidecars directory not found: {sidecars_root}")

    sidecars: list[dict[str, Any]] = []
    for path in sorted(sidecars_root.rglob("*.meta.yaml")):
        try:
            with path.open("r", encoding="utf-8") as handle:
                parsed = yaml.safe_load(handle) or {}
        except yaml.YAMLError as exc:
            print(f"Warning: skipping invalid YAML {path}: {exc}")
            continue

        if not isinstance(parsed, dict):
            print(f"Warning: skipping non-mapping YAML {path}")
            continue

        sidecars.append(parsed)

    return sidecars
