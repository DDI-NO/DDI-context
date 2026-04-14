# Domain: mds

## Variables

### age

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- logic: CAST(COALESCE(FLOOR(CAST((CAST(((@Field1) - (@Field2))AS FLOAT4)/365) AS
            numeric)),FLOOR((EXTRACT(YEAR FROM @Field1)) - (@Field3))) AS numeric)
- synonyms: ['Age', 'age', 'AGE']

### date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Date', 'date', 'DATE']

### label

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- logic: COALESCE(@Field2, @Field1)
- synonyms: ['Label', 'label', 'LABEL']

### mds_2_redflags

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['mds_2_redflags', 'mds 2 redflags', 'MDS_2_REDFLAGS']

### mds_2_supportive

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['mds_2_supportive', 'mds 2 supportive', 'MDS_2_SUPPORTIVE']

### mds_abs_excl

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['mds_abs_excl', 'mds abs excl', 'MDS_ABS_EXCL']

### mds_n_redflags

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['mds_n_redflags', 'mds n redflags', 'MDS_N_REDFLAGS']

### mds_n_supportive

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['mds_n_supportive', 'mds n supportive', 'MDS_N_SUPPORTIVE']

### mds_park

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['mds_park', 'mds park', 'MDS_PARK']

### mds_redflags_eqless_supportive

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['mds_redflags_eqless_supportive', 'mds redflags eqless supportive', 'MDS_REDFLAGS_EQLESS_SUPPORTIVE']
