# DDI Context Repository

## 1) Purpose

This repository provides LLM-ready context files for the Dementia Disease Initiation (DDI) study and the minimal Python pipeline that generates part of those files from metadata sidecars.

## 2) Intended Audience

- Primary: researchers, analysts, and tool users who want to provide DDI context to chat tools and agents.
- Secondary: maintainers who regenerate context files.

## 3) What Is In This Repository

### Context for LLM/Agent use

- `context/core/`: project-level concepts, conventions, and time semantics.
- `context/domains/`: per-domain variable documentation files.
- `context/index/`: cross-domain variable index (`var_index.yaml`).

### Generation code

- `src/context_builder/`: minimal Python pipeline for loading sidecars and generating context artifacts.
- Maintainer documentation is in `src/context_builder/README.md`.

## 4) How To Use The Context Files

### Typical usage pattern

1. Start with files in `context/core/` for shared semantics.
2. Add one or more files from `context/domains/` relevant to your question or task.
3. Use `context/index/var_index.yaml` to discover variable names and locate domain files.

### Suggested prompt workflow

- Include core context first.
- Include selected domain files second.
- Ask your question with explicit variable names if possible.

## 5) Regenerating Generated Context

Run from repository root:

```bash
PYTHONPATH=src python -m context_builder.main
```

This updates generated domain files and `context/index/var_index.yaml` from sidecar metadata.

For implementation details and maintenance notes, see `src/context_builder/README.md`.