from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class Variable:
    name: str
    display_id: str
    domain: str
    level: str
    type: str
    definition: str
    allowed_values: list[Any]
    synonyms: list[str]
    source_schema_element: str | None
    derivation: dict[str, Any]


def _field_map(sidecar: dict[str, Any]) -> dict[str, dict[str, Any]]:
    annotations = sidecar.get("display_field_annotations")
    if not isinstance(annotations, dict):
        return {}

    fields = annotations.get("fields")
    if isinstance(fields, dict):
        return {str(k): v for k, v in fields.items() if isinstance(v, dict)}

    # Current sidecars store fields directly under display_field_annotations.
    return {str(k): v for k, v in annotations.items() if isinstance(v, dict)}


def normalize_variables(sidecars: list[dict[str, Any]]) -> list[Variable]:
    variables: list[Variable] = []

    for sidecar in sidecars:
        for display_id, field in _field_map(sidecar).items():
            export = field.get("export") if isinstance(field.get("export"), dict) else {}
            if export.get("included_via_display_version") != "dump":
                continue

            resolution = field.get("resolution") if isinstance(field.get("resolution"), dict) else {}
            semantics = field.get("semantics") if isinstance(field.get("semantics"), dict) else {}
            source = field.get("source") if isinstance(field.get("source"), dict) else {}
            derivation = field.get("derivation") if isinstance(field.get("derivation"), dict) else {}

            canonical_name = resolution.get("canonical_name")
            if not canonical_name:
                continue

            allowed_values = field.get("allowed_values")
            if not isinstance(allowed_values, list):
                allowed_values = []

            synonyms = resolution.get("synonyms")
            if not isinstance(synonyms, list):
                synonyms = []

            source_schema_element = source.get("schema_element")
            if source_schema_element is not None:
                source_schema_element = str(source_schema_element)

            variables.append(
                Variable(
                    name=str(canonical_name),
                    display_id=str(display_id),
                    domain=str(semantics.get("domain", "")),
                    level=str(semantics.get("level", "")),
                    type=str(semantics.get("value_type", "")),
                    definition=str(field.get("definition", "")),
                    allowed_values=allowed_values,
                    synonyms=[str(value) for value in synonyms],
                    source_schema_element=source_schema_element,
                    derivation=derivation,
                )
            )

    return variables
