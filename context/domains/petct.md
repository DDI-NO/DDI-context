# Domain: petct

## Variables

### age

- type: numeric
- level: visit
- definition: Participant age at the time of the FDG-PET-CT session.
- logic: CAST(COALESCE(FLOOR(CAST((CAST(((@Field1) - (@Field2))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @Field1)) - (@Field3))) AS numeric)
- synonyms: ['Age', 'age', 'AGE']

### date

- type: date
- level: visit
- definition: Date when the FDG-PET-CT session was performed.
- synonyms: ['Date', 'date', 'DATE']

### label

- type: text
- level: visit
- definition: Label identifying the FDG-PET-CT report record.
- logic: COALESCE(@Field2, @Field1)
- synonyms: ['Label', 'label', 'LABEL']

### petct_blood_gluc

- type: text
- level: visit
- definition: Blood glucose level recorded for the FDG-PET-CT study.
- synonyms: ['Blood-glucose', 'blood-glucose', 'PETCT_BLOOD_GLUC', 'petct_blood_gluc']

### petct_prev_date

- type: date
- level: visit
- definition: Date of the previous PET study used for comparison, if available.
- synonyms: ['Date of previous PET', 'date of previous pet', 'PETCT_PREV_DATE', 'petct_prev_date']

### petct_status

- type: text
- level: visit
- definition: Status classification recorded for the FDG-PET-CT report.
- synonyms: ['Status', 'status', 'PETCT_STATUS', 'petct_status']
