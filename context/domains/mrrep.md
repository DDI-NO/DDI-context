# Domain: mrrep

## Variables

### age

- type: numeric
- level: visit
- definition: Participant age at the time of the MRI session.
- logic: CAST(COALESCE(FLOOR(CAST((CAST(((@Field1) - (@Field2))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @Field1)) - (@Field3))) AS numeric)
- synonyms: ['Age', 'age', 'AGE']

### date

- type: date
- level: visit
- definition: Date when the MRI session was performed.
- synonyms: ['Date', 'date', 'DATE']

### koedam_pa_score

- type: numeric
- level: visit
- definition: Koedam posterior atrophy score recorded in the MRI report.
- synonyms: ['Koedam PA Score', 'koedam pa score', 'Koedam_PA_Score', 'koedam_pa_score']

### mri_conclu

- type: text
- level: visit
- definition: Overall interpretation of the MRI study.
- synonyms: ['Conclusion', 'conclusion', 'MRI_CONCLU', 'mri_conclu']

### mri_date

- type: date
- level: visit
- definition: Date when the MRI session was performed.
- synonyms: ['Session Date', 'session date', 'MRI_DATE', 'mri_date']

### mri_fazekas

- type: text
- level: visit
- definition: Fazekas score recorded in the MRI report.
- synonyms: ['Fazekas', 'fazekas', 'MRI_FAZEKAS', 'mri_fazekas']

### mri_glob_cereb_atro

- type: text
- level: visit
- definition: MRI visual rating for global cerebral atrophy.
- synonyms: ['Global cerebral atrophy', 'global cerebral atrophy', 'MRI_GLOB_CEREB_ATRO', 'mri_glob_cereb_atro']

### mri_mta_left

- type: text
- level: visit
- definition: MRI visual rating for left medial temporal atrophy.
- synonyms: ['Medial temporal atrophy - Left', 'medial temporal atrophy - left', 'MRI_MTA_LEFT', 'mri_mta_left']

### mri_mta_right

- type: text
- level: visit
- definition: MRI visual rating for right medial temporal atrophy.
- synonyms: ['Medial temporal atrophy - Right', 'medial temporal atrophy - right', 'MRI_MTA_RIGHT', 'mri_mta_right']

### mri_prev_date

- type: date
- level: visit
- definition: Date of the previous MRI study used for comparison, if available.
- synonyms: ['Date of previous MRI', 'date of previous mri', 'MRI_PREV_DATE', 'mri_prev_date']

### mri_reader

- type: text
- level: visit
- definition: Reader or interpreter of the MRI study.
- synonyms: ['Reader', 'reader', 'MRI_READER', 'mri_reader']

### mri_status

- type: text
- level: visit
- definition: Status classification recorded for the MRI report. Categorical normal/abnormal classification based on the overall interpretation of the MRI report.
- synonyms: ['MRI Status', 'status', 'MRI_STATUS', 'mri_status']

### mri_tech

- type: text
- level: visit
- definition: MRI acquisition technique described in the report.
- synonyms: ['Technique', 'technique', 'MRI_TECH', 'mri_tech']
