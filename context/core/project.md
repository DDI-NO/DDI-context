# DDI — Core Context

## Study description
The Dementia Disease Initiation (DDI) study is a longitudinal observational cohort
investigating early stages of dementia.

Participants include:
- individuals with mild cognitive impairment (MCI) or cognitive complaints
- healthy controls

Subjects are followed for up to 10 years. While protocol visits are planned at
approximately 2-year intervals.

The study endpoint is development of dementia.

---

## Dataset description
Longitudinal multimodal dataset including:
- clinical and demographic variables
- medical history
- cognitive assessments
- imaging (MRI, PET)
- CSF and blood biomarkers

---

## Unit of analysis
- Primary unit: **visit**
- Grouping variable: `subject_label`

Each row represents one subject visit.

---

## Dataset structure

| Level | Description |
|------|------------|
| subject | static subject-level variables |
| visit | longitudinal observations |
| experiment | modality-specific data (CSF, MRI, etc.) |

---

## Key identifiers
- `subject_label`: unique subject identifier
- `visit_id`: visit index (ordered)
- `<prefix>_label`: experiment instance identifier (XNAT), e.g., `csf_label`, `mri_label`
- `<prefix>_date`: date of experiment (if applicable)