# Domain: mrrep

## Variables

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

### koedam_pa_score

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Status', 'status', 'koedam_pa_score']

### mri_conclu

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Conclusion', 'conclusion', 'MRI_CONCLU', 'mri_conclu']

### mri_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Session Date', 'session date', 'MRI_DATE', 'mri_date']

### mri_fazekas

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Fazekas', 'fazekas', 'MRI_FAZEKAS', 'mri_fazekas']

### mri_glob_cereb_atro

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Global cerebral atrophy', 'global cerebral atrophy', 'MRI_GLOB_CEREB_ATRO', 'mri_glob_cereb_atro']

### mri_mta_left

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Medial temporal atrophy - Left', 'medial temporal atrophy - left', 'MRI_MTA_LEFT', 'mri_mta_left']

### mri_mta_right

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Medial temporal atrophy - Right', 'medial temporal atrophy - right', 'MRI_MTA_RIGHT', 'mri_mta_right']

### mri_prev_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Date of previous MRI', 'date of previous mri', 'MRI_PREV_DATE', 'mri_prev_date']

### mri_reader

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Reader', 'reader', 'MRI_READER', 'mri_reader']

### mri_status

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Status', 'status', 'MRI_STATUS', 'mri_status']

### mri_tech

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Technique', 'technique', 'MRI_TECH', 'mri_tech']
