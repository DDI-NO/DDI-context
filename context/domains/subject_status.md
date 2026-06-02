# Domain: subject_status

## Variables

### consent

- type: boolean
- level: subject
- definition: Indicates whether signed informed consent was obtained from the subject for study participation.
- values:
  - True
  - False
- synonyms: ['signed_consent']

### finish_date

- type: date
- level: subject
- definition: Calendar date marking the end of active study participation for non-active subject statuses.
- synonyms: ['end_of_participation_date']

### inclusion

- type: boolean
- level: subject
- definition: Indicates whether the subject met study inclusion criteria at enrollment.
- values:
  - True
  - False
- synonyms: ['Included', 'Fullfilled Inclusion Criteria', 'Met Inclusion Criteria']

### status

- type: categorical
- level: subject
- definition: Current enrollment lifecycle status of the subject in the study, including active participation, withdrawal, exclusion, endpoint, completion, or other non-standard outcomes.
- values:
  - active
  - excluded
  - withdraw
  - deceased
  - endpoint
  - complete
  - other
- synonyms: ['subject_status', 'Subject Status', 'enrollment_status', 'Enrollment Status']

### subject_enrollment_date

- type: date
- level: subject
- definition: Calendar date when the subject was enrolled into the APGEM study cohort. The value is expected in ISO-like YYYY-MM-DD format as entered in the enrollment form.

### subject_status_comments

- type: text
- level: subject
- definition: Free-text comments providing additional context for subject enrollment or status changes.
- synonyms: ['status_comment']

### withdrawal_reason

- type: categorical
- level: subject
- definition: Reason for study withdrawal when subject status is withdraw, captured as predefined coded categories.
- values:
  - Unknown
  - Moving_out
  - Disease
  - Not_interested
  - Difficulties_performing_tests
  - Does_not_want_procedures
  - other_reason
