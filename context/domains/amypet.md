# Domain: amypet

## Variables

### age

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- logic: CAST(COALESCE(FLOOR(CAST((CAST(((@Field1) - (@Field2))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @Field1)) - (@Field3))) AS numeric)
- synonyms: ['Age', 'age', 'AGE']

### amypet_conclu

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Conclusion', 'conclusion', 'AMYPET_CONCLU', 'amypet_conclu']

### amypet_prev_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Previous Date', 'previous date', 'AMYPET_PREV_DATE', 'amypet_prev_date']

### amypet_tracer

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Tracer', 'tracer', 'AMYPET_TRACER', 'amypet_tracer']

### amypet_tracer_other

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Tracer Other', 'tracer other', 'AMYPET_TRACER_OTHER', 'amypet_tracer_other']

### date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Date', 'date', 'DATE']
