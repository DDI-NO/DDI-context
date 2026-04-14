# Domain: madrs

## Variables

### age

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- logic: CAST(COALESCE(FLOOR(CAST((CAST(((@Field1) - (@Field2))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @Field1)) - (@Field3))) AS numeric)
- synonyms: ['Age', 'age', 'AGE']

### apparent_sadness

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['apparent_sadness', 'apparent sadness', 'APPARENT_SADNESS']

### concentration_difficulties

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['concentration_difficulties', 'concentration difficulties', 'CONCENTRATION_DIFFICULTIES']

### date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Date', 'date', 'DATE']

### inability_feel

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['inability_feel', 'inability feel', 'INABILITY_FEEL']

### inner_tension

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['inner_tension', 'inner tension', 'INNER_TENSION']

### label

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- logic: COALESCE(@Field2, @Field1)
- synonyms: ['Label', 'label', 'LABEL']

### lassitude

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['lassitude', 'LASSITUDE', 'Lassitude']

### madrs_score

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['madrs_score', 'madrs score', 'MADRS_SCORE']

### pessimistic_thoughts

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['pessimistic_thoughts', 'pessimistic thoughts', 'PESSIMISTIC_THOUGHTS']

### reduced_appetite

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['reduced_appetite', 'reduced appetite', 'REDUCED_APPETITE']

### reduced_sleep

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['reduced_sleep', 'reduced sleep', 'REDUCED_SLEEP']

### reported_sadness

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['reported_sadness', 'reported sadness', 'REPORTED_SADNESS']

### suicidal_thoughts

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['suicidal_thoughts', 'suicidal thoughts', 'SUICIDAL_THOUGHTS']
