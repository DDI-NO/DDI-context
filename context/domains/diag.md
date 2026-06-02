# Domain: diag

## Variables

### age

- type: numeric
- level: visit
- definition: Participant age at the time of the diagnostic/staging assessment.
- logic: CAST(COALESCE(FLOOR(CAST((CAST(((@Field1) - (@Field2))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @Field1)) - (@Field3))) AS numeric)
- synonyms: ['Age', 'age', 'AGE']

### date

- type: date
- level: visit
- definition: Date when the diagnostic assessment was performed.
- synonyms: ['Date', 'date', 'DATE']

### diag

- type: numeric
- level: visit
- definition: Etiological diagnosis assigned at the diagnostic assessment.
- synonyms: ['Diagnosis', 'diagnosis', 'DIAG', 'diag']

### diag_age

- type: numeric
- level: visit
- definition: Participant age when the etiological diagnosis was established.
- synonyms: ['Age at diagnosis', 'age at diagnosis', 'DIAG_AGE', 'diag_age']

### diag_date

- type: date
- level: visit
- definition: Date when the etiological diagnosis was established.
- synonyms: ['Date of diagnosis', 'date of diagnosis', 'DIAG_DATE', 'diag_date']

### diag_other_def

- type: text
- level: visit
- definition: Free-text specification of the etiological diagnosis when "Other" is used.
- synonyms: ['Diagnosis other definition', 'diagnosis other definition', 'DIAG_OTHER_DEF', 'diag_other_def']

### diag_park

- type: numeric
- level: visit
- definition: Indicator of whether Parkinson's disease has been diagnosed.
- values:
  - 0
  - 1
- synonyms: ["Diagnosis of Parkinson's disease", "diagnosis of parkinson's disease", 'DIAG_PARK', 'diag_park']

### diag_park_years

- type: numeric
- level: visit
- definition: Year when Parkinson's disease was diagnosed.
- synonyms: ["Parkinson's diagnosis year", "parkinson's diagnosis year", 'DIAG_PARK_YEARS', 'diag_park_years']

### label

- type: text
- level: visit
- definition: Label identifying the diagnosis record.
- logic: COALESCE(@Field2, @Field1)
- synonyms: ['Label', 'label', 'LABEL']

### scd_symptoms

- type: numeric
- level: visit
- definition: Subjective cognitive decline symptoms reported at the diagnostic/staging assessment.
- synonyms: ['Subjective cognitive decline', 'SCD symptoms', 'scd symptoms', 'scd_symptoms']

### stag

- type: numeric
- level: visit
- definition: Cognitive stage assigned at the diagnostic assessment. Integer coded.
- values:
  - 0
  - 1
  - 2
  - 3
  - 4
- synonyms: ['Cognitive Stage', 'cognitive stage', 'Cognitive staging', 'Staging', 'staging', 'STAG', 'stag']

### stag_other_def

- type: text
- level: visit
- definition: Free-text specification of cognitive staging when "Other" is used.
- synonyms: ['Other definition for staging', 'other definition for staging', 'STAG_OTHER_DEF', 'stag_other_def']

### stag_text

- type: categorical
- level: visit
- definition: Label representation of cognitive staging, derived from coded values.
- values:
  - CN
  - NN
  - SCD
  - MCI
  - Dementia
- logic: CASE
    	WHEN @Field1 = 0 THEN 'CN'
		WHEN @Field1 = 1 THEN 'NN'
        WHEN @Field1 = 2 THEN 'SCD'
        WHEN @Field1 = 3 THEN 'MCI'
        WHEN @Field1 = 4 THEN 'Dementia'
      	ELSE NULL
      END
- synonyms: ['Staging text', 'staging text', 'STAG_TEXT', 'stag_text']

### stag_with_criteria

- type: numeric
- level: visit
- definition: Legacy Cognitive stage variable, which includes recruiting source in the categorical staging variable. Integer coded.
- synonyms: ['Legacy Staging', 'legacy staging', 'STAG_WITH_CRITERIA', 'stag_with_criteria']

### stag_with_criteria_text

- type: categorical
- level: visit
- definition: Label representation of legacy cognitive staging, derived from coded values.
- values:
  - NC
  - NCFD
  - NC-NN
  - SCD
  - SCD-Other
  - MCI
  - MCI-Other
  - Dementia
  - NCFD-NN
  - PD-N
  - PD-NN
- logic: CASE
    	WHEN @Field1 = 1 THEN 'NC'
        WHEN @Field1 = 2 THEN 'NCFD'
        WHEN @Field1 = 3 THEN 'NC-NN'
        WHEN @Field1 = 4 THEN 'SCD'
        WHEN @Field1 = 5 THEN 'SCD-Other'
        WHEN @Field1 = 6 THEN 'MCI'
        WHEN @Field1 = 7 THEN 'MCI-Other'
        WHEN @Field1 = 8 THEN 'Dementia'
        WHEN @Field1 = 9 THEN 'NCFD-NN'
        WHEN @Field1 = 10 THEN 'PD-N'
        WHEN @Field1 = 11 THEN 'PD-NN'
      	ELSE NULL
      END
- synonyms: ['Staging text', 'staging text', 'STAG_WITH_CRITERIA_TEXT', 'stag_with_criteria_text']
