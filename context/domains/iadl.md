# Domain: iadl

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

### finances

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['finances', 'FINANCES', 'Finances']

### food

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['food', 'FOOD', 'Food']

### housekeeping

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['housekeeping', 'HOUSEKEEPING', 'Housekeeping']

### iadl_score

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['iadl_score', 'iadl score', 'IADL_SCORE']

### laundry

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['laundry', 'LAUNDRY', 'Laundry']

### medications

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['medications', 'MEDICATIONS', 'Medications']

### shopping

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['shopping', 'SHOPPING', 'Shopping']

### telephone

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['telephone', 'TELEPHONE', 'Telephone']

### transportation

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['transportation', 'TRANSPORTATION', 'Transportation']
