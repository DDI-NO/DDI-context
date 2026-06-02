# Domain: dem

## Variables

### edu_level

- type: numeric
- level: visit
- definition: Highest education level completed.
- synonyms: ['Education Level', 'education level', 'EDU_LEVEL', 'edu_level']

### edu_years

- type: numeric
- level: visit
- definition: Number of years of formal education completed.
- synonyms: ['Education Years', 'education years', 'EDU_YEARS', 'edu_years']

### language

- type: numeric
- level: visit
- definition: Primary language recorded for the participant. Integer coded.
- synonyms: ['Language', 'language', 'LANGUAGE']

### language_other

- type: text
- level: visit
- definition: Free-text specification of language when "Other" is selected.
- synonyms: ['Language Other', 'language other', 'LANGUAGE_OTHER', 'language_other']

### nation

- type: numeric
- level: visit
- definition: Nation recorded for the participant. Integer coded.
- synonyms: ['Nation', 'nation', 'NATION']

### nation_other

- type: text
- level: visit
- definition: Free-text specification of nation when "Other" is selected.
- synonyms: ['Nation Other', 'nation other', 'NATION_OTHER', 'nation_other']

### recruit

- type: numeric
- level: visit
- definition: Recruitment source or pathway recorded for the participant. Integer coded.
- synonyms: ['Recruitment', 'recruitment', 'RECRUIT', 'recruit']

### recruit_other

- type: text
- level: visit
- definition: Free-text specification of recruitment when "Other" is selected.
- synonyms: ['Recruit Other', 'recruit other', 'RECRUIT_OTHER', 'recruit_other']

### recruit_text

- type: categorical
- level: visit
- definition: Label representation of recruitment source derived from coded values.
- values:
  - Advertisement
  - Referral to memory clinic
  - Continuation from another study
  - Cohabitant/spouse
  - Other
- logic: CASE @Field1
    WHEN 0 THEN 'Advertisement'
WHEN 1 THEN 'Referral to memory clinic'
WHEN 2 THEN 'Continuation from another study'
WHEN 3 THEN 'Cohabitant/spouse'
WHEN 4 THEN 'Other'
ELSE NULL
END
- synonyms: ['Recruitment Text', 'recruitment text', 'RECRUIT_TEXT', 'recruit_text']

### subj_group

- type: numeric
- level: visit
- definition: Group classification assigned to the participant.
- synonyms: ['Subject group', 'subject group', 'SUBJ_GROUP', 'subj_group']

### subj_group_text

- type: categorical
- level: visit
- definition: Label representation of group classification assigned to the participant, derived from coded values.
- values:
  - Cognitive symptom group
  - Parkinsonism symptom group
  - Spouse control group
  - Ordinary control group
  - Orthopedic control group
  - Family history "control" group
  - Cognitive symptom - extension from previous study group
  - Neuropsychiatric symptoms group
  - Skogholts disease
- logic: CASE @Field1
        when 0 then 'Cognitive symptom group'
        when 1 then 'Parkinsonism symptom group'
        when 2 then 'Spouse control group'
        when 3 then 'Ordinary control group'
        when 4 then 'Orthopedic control group'
        when 5 then 'Family history "control" group'
        when 6 then 'Cognitive symptom - extension from previous study group'
        when 7 then 'Neuropsychiatric symptoms group'
        when 8 then 'Skogholts disease'
      	ELSE NULL
      END
- synonyms: ['Subject group text', 'subject group text', 'SUBJ_GROUP_TEXT', 'subj_group_text']
