from __future__ import annotations

from pathlib import Path

from context_builder.normalizer import Variable


def _render_variable(variable: Variable) -> list[str]:
    lines = [
        f"### {variable.name}",
        "",
        f"- type: {variable.type}",
        f"- level: {variable.level}",
        f"- definition: {variable.definition}",
    ]

    if variable.allowed_values:
        lines.append("- values:")
        for value in variable.allowed_values:
            lines.append(f"  - {value}")

    if variable.derivation:
        derived_from = variable.derivation.get("depends_on_display_fields")
        logic = variable.derivation.get("input")
        if derived_from:
            lines.append(f"- derived_from: {derived_from}")
        if logic:
            lines.append(f"- logic: {logic}")

    if variable.synonyms:
        lines.append(f"- synonyms: {variable.synonyms}")

    lines.append("")
    return lines


def write_domain_markdown(grouped_variables: dict[str, list[Variable]], output_root: Path) -> None:
    output_root.mkdir(parents=True, exist_ok=True)

    for domain in sorted(grouped_variables):
        variables = sorted(
            grouped_variables[domain],
            key=lambda value: (value.name, value.display_id),
        )

        lines = [f"# Domain: {domain}", "", "## Variables", ""]
        for variable in variables:
            lines.extend(_render_variable(variable))

        path = output_root / f"{domain}.md"
        path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
