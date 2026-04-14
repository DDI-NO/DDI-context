from __future__ import annotations

from pathlib import Path

import yaml

from context_builder.normalizer import Variable


def write_var_index(grouped_variables: dict[str, list[Variable]], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    entries: list[dict[str, object]] = []
    for domain in sorted(grouped_variables):
        variables = sorted(
            grouped_variables[domain],
            key=lambda value: (value.name, value.display_id),
        )
        for variable in variables:
            entries.append(
                {
                    "name": variable.name,
                    "domain": domain,
                    "file": f"context/domains/{domain}.md",
                    "synonyms": variable.synonyms,
                    "level": variable.level,
                    "type": variable.type,
                }
            )

    with output_path.open("w", encoding="utf-8") as handle:
        yaml.safe_dump(entries, handle, sort_keys=False, allow_unicode=False)
