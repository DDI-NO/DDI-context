# Domain: iadl

## Variables

### age

- type: numeric
- level: visit
- definition: Participant age at the time of the IADL assessment.
- logic: CAST(COALESCE(FLOOR(CAST((CAST(((@Field1) - (@Field2))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @Field1)) - (@Field3))) AS numeric)
- synonyms: ['Age', 'age', 'AGE']

### date

- type: date
- level: visit
- definition: Date when the IADL assessment was performed.
- synonyms: ['Date', 'date', 'DATE']

### finances

- type: text
- level: visit
- definition: IADL item score for handling finances.
- synonyms: ['finances', 'FINANCES', 'Finances']

### food

- type: text
- level: visit
- definition: IADL item score for food preparation.
- synonyms: ['food', 'FOOD', 'Food']

### housekeeping

- type: text
- level: visit
- definition: IADL item score for housekeeping.
- synonyms: ['housekeeping', 'HOUSEKEEPING', 'Housekeeping']

### iadl_score

- type: numeric
- level: visit
- definition: Total IADL score.
- synonyms: ['iadl_score', 'iadl score', 'IADL_SCORE']

### laundry

- type: text
- level: visit
- definition: IADL item score for laundry.
- synonyms: ['laundry', 'LAUNDRY', 'Laundry']

### medications

- type: text
- level: visit
- definition: IADL item score for responsibility for medications.
- synonyms: ['medications', 'MEDICATIONS', 'Medications']

### shopping

- type: text
- level: visit
- definition: IADL item score for shopping.
- synonyms: ['shopping', 'SHOPPING', 'Shopping']

### telephone

- type: text
- level: visit
- definition: IADL item score for ability to use the telephone.
- synonyms: ['telephone', 'TELEPHONE', 'Telephone']

### transportation

- type: text
- level: visit
- definition: IADL item score for transportation.
- synonyms: ['transportation', 'TRANSPORTATION', 'Transportation']
