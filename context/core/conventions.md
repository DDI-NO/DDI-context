# DDI Dataset — Conventions

## Naming conventions

- DDI stands for Dementia Disease Initiation, the name of the study.

### Suffixes
- `_text` → human-readable label (not for modeling)
- `_date` → date of measurement
- `_age` → age at measurement
- `_norm` → flag indicating whether a value is considered normal or abnormal based on predefined thresholds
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
- `ugot_` → University of Gothenburg assays
- `ahus_` → Akershus University Hospital assays
- `msd_` → Meso Scale Discovery assays
- `simoa_` → Single Molecule Array assays
- `amypet_` → amyloid PET imaging
- `mri_` → MRI imaging
- `petct_` → PET/CT imaging
- `dat_` → DAT imaging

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
- Boolean variables → {0,1} and {"true","false"} (consistent within variable)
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
- Inspect batch effects (`*_plate`)
- Confirm visit ordering before longitudinal operations

--- 

## ATN biomarkers

### Amyloid status (A)

Amyloid status can be determined by different means: 
- By default the `a` variable is used. It is based on the Aβ42/Aβ40 ratio. Cutoff point of 0.0774. It is the main variable for amyloid status classification in the CSF domain.

Amyloid status/positivity determines AD pathology and is defined as follows:
- `a=1` → amyloid positive (A+)
- `a=0` → amyloid negative (A-)

### Tau status (T)

Tau status is determined by the `t` variable, which is based on `csf_ptau`.

### Neurodegeneration status (N)

Neurodegeneration status is determined by the `n` variable, which is based on `csf_tottau`.