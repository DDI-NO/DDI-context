# DDI Dataset — Conventions

## Naming conventions

### Suffixes
- `_text` → human-readable label (not for modeling)
- `_date` → date of measurement
- `_age` → age at measurement
- `_norm` → normalized value (lab-specific reference)
- `_mean`, `_cv` → assay summary statistics
- `_plate` → assay batch identifier

### Prefixes (domains)
- `csf_` → cerebrospinal fluid biomarkers
- `bl_` → blood laboratory variables
- `mmse_` → MMSE items and totals
- `cerad_` → CERAD battery
- `tmt_` → Trail Making Test
- `cowat_` → verbal fluency
- `vosp_` → visuospatial tests
- `cdr_` → Clinical Dementia Rating
- `moca_` → MoCA
- `ugot_`, `msd_`, `simoa_` → assay platforms
- `amypet_`, `mri_`, `petct_`, `dat_` → imaging modalities

---

## Variable types

- categorical (coded) → preferred for analysis
- categorical (text) → reporting only
- continuous → numeric measurements
- ordinal → ordered categories (e.g., staging)

Rule:
- Prefer coded variables over `_text` equivalents.

---

## Levels of data

- subject-level → invariant or derived per subject (e.g., `baseline_*`)
- visit-level → one value per visit (default)

---

## Redundancy patterns

Common paired variables:
- `x` ↔ `x_text`
- item-level ↔ total score

Rule:
- Use totals for modeling unless item-level analysis is required.

---

## Derived variables (naming)

- `baseline_*` → value at first visit
- `last_*` → value at most recent visit
- `*_change` → difference between two timepoints
- `*_progression` → categorical or ordinal transition

Rule:
- Derived variables must specify:
  - source variables
  - temporal rule
  - aggregation method

---

## Encoding assumptions

- Missing values → null
- Boolean variables → {0,1} unless otherwise specified
- Categorical codes → defined in domain files

---

## Joins and keys

Primary keys:
- `subject_label`
- `visit_id`

Rule:
- All longitudinal joins must include both keys unless aggregating to subject level.

---

## Quality checks (for analysis)

- Validate value ranges for biomarkers
- Check normalization flags (`*_norm`)
- Inspect batch effects (`*_plate`)
- Confirm visit ordering before longitudinal operations