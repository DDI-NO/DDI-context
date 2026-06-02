# Domain: amypet

## Variables

### age

- type: numeric
- level: visit
- definition: Participant age at the time of the Amyloid-PET session.
- logic: CAST(COALESCE(FLOOR(CAST((CAST(((@Field1) - (@Field2))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @Field1)) - (@Field3))) AS numeric)
- synonyms: ['Age', 'age', 'AGE', 'participant age', 'subject age', 'age at Amyloid-PET', 'age at assessment']

### amypet_conclu

- type: numeric
- level: visit
- definition: Overall interpretation of the Amyloid-PET result, such as negative, positive, or uncertain.
- synonyms: ['Conclusion', 'conclusion', 'AMYPET_CONCLU', 'amypet_conclu', 'overall interpretation', 'Amyloid-PET interpretation', 'Amyloid PET result', 'amyloid status']

### amypet_prev_date

- type: date
- level: visit
- definition: Date of the previous PET study used for comparison, if available.
- synonyms: ['Previous Date', 'previous date', 'AMYPET_PREV_DATE', 'amypet_prev_date', 'date of previous PET used for comparison', 'previous PET date', 'prior PET date', 'comparison PET date']

### amypet_tracer

- type: text
- level: visit
- definition: Radiotracer used for the Amyloid-PET scan.
- synonyms: ['Tracer', 'tracer', 'AMYPET_TRACER', 'amypet_tracer', 'radiotracer', 'PET tracer', 'Amyloid-PET tracer', 'amyloid tracer']

### amypet_tracer_other

- type: text
- level: visit
- definition: Free-text specification of the tracer when 'Other' is selected.
- synonyms: ['Tracer Other', 'tracer other', 'AMYPET_TRACER_OTHER', 'amypet_tracer_other', 'Tracer (other)', 'other tracer', 'other radiotracer', 'specify other tracer']

### date

- type: date
- level: visit
- definition: Date when the Amyloid-PET session was performed.
- synonyms: ['Date', 'date', 'DATE', 'Date Amyloid-PET', 'Amyloid-PET date', 'Amyloid PET date', 'assessment date']
