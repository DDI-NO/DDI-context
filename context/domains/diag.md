# Domain: diag

## Variables

### age

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- logic: CAST(COALESCE(FLOOR(CAST((CAST(((@Field1) - (@Field2))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @Field1)) - (@Field3))) AS numeric)
- synonyms: ['Age', 'age', 'AGE']

### age

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- logic: CAST(COALESCE(FLOOR(CAST((CAST(((@Field1) - (@Field2))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @Field1)) - (@Field3))) AS numeric)
- synonyms: ['Age', 'age', 'AGE']

### date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Date', 'date', 'DATE']

### date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Date', 'date', 'DATE']

### diag

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Diagnosis', 'diagnosis', 'DIAG', 'diag']

### diag

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Diagnosis', 'diagnosis', 'DIAG', 'diag']

### diag_age

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Age at diagnosis', 'age at diagnosis', 'DIAG_AGE', 'diag_age']

### diag_age

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Age at diagnosis', 'age at diagnosis', 'DIAG_AGE', 'diag_age']

### diag_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Date of diagnosis', 'date of diagnosis', 'DIAG_DATE', 'diag_date']

### diag_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Date of diagnosis', 'date of diagnosis', 'DIAG_DATE', 'diag_date']

### diag_other_def

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Diagnosis other definition', 'diagnosis other definition', 'DIAG_OTHER_DEF', 'diag_other_def']

### diag_other_def

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Diagnosis other definition', 'diagnosis other definition', 'DIAG_OTHER_DEF', 'diag_other_def']

### diag_park

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ["Diagnosis of Parkinson's disease", "diagnosis of parkinson's disease", 'DIAG_PARK', 'diag_park']

### diag_park

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ["Diagnosis of Parkinson's disease", "diagnosis of parkinson's disease", 'DIAG_PARK', 'diag_park']

### diag_park_years

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ["Parkinson's diagnosis year", "parkinson's diagnosis year", 'DIAG_PARK_YEARS', 'diag_park_years']

### diag_park_years

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ["Parkinson's diagnosis year", "parkinson's diagnosis year", 'DIAG_PARK_YEARS', 'diag_park_years']

### label

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- logic: COALESCE(@Field2, @Field1)
- synonyms: ['Label', 'label', 'LABEL']

### label

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- logic: COALESCE(@Field2, @Field1)
- synonyms: ['Label', 'label', 'LABEL']

### scd_symptoms

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['SCD symptoms', 'scd symptoms', 'scd_symptoms']

### scd_symptoms

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['SCD symptoms', 'scd symptoms', 'scd_symptoms']

### stag

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Staging', 'staging', 'STAG', 'stag']

### stag

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Staging', 'staging', 'STAG', 'stag']

### stag_other_def

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Other definition for staging', 'other definition for staging', 'STAG_OTHER_DEF', 'stag_other_def']

### stag_other_def

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Other definition for staging', 'other definition for staging', 'STAG_OTHER_DEF', 'stag_other_def']

### stag_text

- type: categorical
- level: visit
- definition: Label representation derived from coded values.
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

### stag_text

- type: categorical
- level: visit
- definition: Label representation derived from coded values.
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

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Staging', 'staging', 'STAG_WITH_CRITERIA', 'stag_with_criteria']

### stag_with_criteria

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Staging', 'staging', 'STAG_WITH_CRITERIA', 'stag_with_criteria']

### stag_with_criteria_text

- type: categorical
- level: visit
- definition: Label representation derived from coded values.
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

### stag_with_criteria_text

- type: categorical
- level: visit
- definition: Label representation derived from coded values.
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
