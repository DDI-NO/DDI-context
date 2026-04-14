# Context Builder (Maintainer README)

## 1) Purpose

`context_builder` is a minimal Python pipeline that transforms metadata sidecars into LLM-ready context artifacts.

Pipeline output targets:

- `context/domains/<domain>.md`
- `context/index/var_index.yaml`

## 2) Audience

This document is for coders and maintainers of the generation pipeline.

## 3) Minimal Architecture

### Module overview

- `loader.py`: discovers and parses sidecar YAML files.
- `normalizer.py`: flattens sidecars into normalized `Variable` records.
- `partition.py`: groups normalized variables by domain.
- `generators/domain_md.py`: writes one markdown file per domain.
- `generators/var_index.py`: writes global variable index YAML.
- `main.py`: orchestrates load -> normalize -> partition -> generate.

### Current flow

1. Load sidecars recursively.
2. Keep only fields where `included_via_display_version == "dump"`.
3. Normalize field metadata to flat variable objects.
4. Partition by `semantics.domain`.
5. Render domain markdown files.
6. Render variable index YAML.

## 4) Runtime Requirements

- Python 3.11+
- PyYAML

## 5) Run Commands

Run from repository root:

```bash
PYTHONPATH=src python -m context_builder.main
```

## 6) Input Contract (Current Assumptions)

- Sidecars live in sibling repository:
  - `../ddi-dataset-model/sidecars/**/**_display.meta.yaml`
- Field metadata shape expected under `display_field_annotations`.
- Normalizer supports both:
  - direct field map under `display_field_annotations`
  - nested map under `display_field_annotations.fields`

## 7) Output Contract

### Domain files

For each domain:

- file path: `context/domains/<domain>.md`
- includes variable sections with type, level, definition
- conditionally includes values, derivation, synonyms

### Variable index

- file path: `context/index/var_index.yaml`
- list entries include:
  - `name`, `domain`, `file`, `synonyms`, `level`, `type`

## 8) Known Caveats

- Some upstream sidecars may be malformed YAML.
- Loader currently skips invalid sidecar files with a warning instead of failing the full run.
- Duplicate canonical variables can appear if upstream sidecars define overlapping records.

## 9) Maintenance Checklist (Before Commit)

1. Run generation command from repo root.
2. Confirm expected files are updated.
3. Spot-check one domain file and index entries.
4. Ensure no `__pycache__` artifacts are committed.
5. Keep README docs aligned with actual behavior.

## 10) Future Enhancements (Optional, Out of Minimal Scope)

- explicit deduplication policy
- stronger schema validation
- richer derivation rendering
- lightweight tests for loader and normalizer
