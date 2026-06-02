# agents.md

This repository contains the markdown context documentation for LLMs and agents for the Dementia Disease Initiation study and source code for its generation.

## Goal for automated agents

- Help improve the sidecar generation codebase
- Help maintain the context documentation
- Suggest improvements to the context structure and content

## Project layout (high-level)

- `agents.md`: This file, containing documentation and guidelines for the agents.
- `src/context_builder/`: Source code for generating domain and variable index md files from metadata sidecars residing in `ddi-dataset-model` repository.
- `context/`: Main folder for the context markdown files, with three subfolders:
  - `core/`: Contains the core context markdown files that describe the DDI project, its goals, and general information about the data and metadata.
  - `domains/`: Contains domain-specific context markdown files, organized by domain (e.g., `diagnosis/`, `cs/`, etc.), which provide detailed information about the variables and data structures within each domain.
  - `index/`: Contains the var_index.md file, which serves as an index of all variables across domains, providing a comprehensive overview of the available data and metadata.

## Common tasks

- 

### Build 

- `PYTHONPATH=src python -m context_builder.main`

Automatically generate domain and variable index md files from metadata sidecars residing in `ddi-data-model` repository.