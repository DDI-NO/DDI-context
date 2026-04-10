# DDI Dataset — Time Semantics

## Temporal structure

- Data is longitudinal at the **visit level**
- Each subject has multiple visits indexed by `visit_id`
- Dates may be available per modality (e.g., `csf_date`, `mri_date`)

---

## Visit ordering

Primary ordering:
- `visit_id` (integer, increasing)

Secondary ordering:
- date variables (when available)

Rule:
- Use `visit_id` for consistent longitudinal indexing
- Use dates for time-delta calculations

---

## Baseline definition

Baseline = visit_id = 1

Operational rule:
- minimum `visit_id` per `subject_label`

Derived variables:
- `baseline_*`

---

## Last observation

Last = visit_id = max(`visit_id`) per subject

Operational rule:
- maximum `visit_id` per `subject_label`

Derived variables:
- `last_*`

---

## Time deltas

Common variables:
- `years_from_baseline`

Rule:
- Prefer explicit time variables over recomputing from dates

---

## Modality-specific timing

Different modalities may be measured at different dates:
- CSF, MRI, PET, cognitive tests

Rule:
- Do not assume same-day acquisition across modalities
- Align by visit unless higher precision is required

---

## Longitudinal derivations

### Baseline extraction
Select value at:
- visit_id = 1 per subject

### Last extraction
Select value at:
- max(`visit_id`) per subject

### Change computation
Typical forms:
- absolute: `x_last - x_baseline`
- relative: `(x_last - x_baseline) / x_baseline`

---

## Progression

Progression variables describe transitions over time.

Examples:
- stage transitions (`stag`)
- AT(N) transitions

---

## Censoring and missing visits

- Subjects may have irregular follow-up
- Visits are not guaranteed at fixed intervals

Rule:
- Do not assume uniform spacing
- Use explicit time variables when modeling trajectories

---

## Alignment rules (critical)

When combining variables:
- same visit → safe
- different modalities → verify dates

Rule:
- Prefer within-visit comparisons
- For cross-modality, check temporal proximity

---

## Analytical guidance

- Group by `subject_label` for longitudinal models
- Use mixed-effects models for repeated measures
- Validate monotonicity of time variables before modeling