# Domain: dat

## Variables

### age

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- logic: CAST(COALESCE(FLOOR(CAST((CAST(((@Field1) - (@Field2))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @Field1)) - (@Field3))) AS numeric)
- synonyms: ['Age', 'age', 'AGE']

### dat_conclu

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Conclusion', 'conclusion', 'DAT_CONCLU', 'dat_conclu']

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
