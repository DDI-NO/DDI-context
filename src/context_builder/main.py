from __future__ import annotations

from pathlib import Path

from context_builder.generators.domain_md import write_domain_markdown
from context_builder.generators.var_index import write_var_index
from context_builder.loader import load_sidecars
from context_builder.normalizer import normalize_variables
from context_builder.partition import partition_by_domain


def run_pipeline() -> None:
    repo_root = Path(__file__).resolve().parents[2]
    domains_root = repo_root / "context" / "domains"
    var_index_path = repo_root / "context" / "index" / "var_index.yaml"

    sidecars = load_sidecars()
    variables = normalize_variables(sidecars)
    grouped = partition_by_domain(variables)
    write_domain_markdown(grouped, domains_root)
    write_var_index(grouped, var_index_path)


if __name__ == "__main__":
    run_pipeline()
