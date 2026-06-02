# Domain: cs

## Variables

### age

- type: numeric
- level: visit
- definition: Participant age at the time of the cognitive screening assessment.
- logic: CAST(COALESCE(FLOOR(CAST((CAST(((@Field1) - (@Field2))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @Field1)) - (@Field3))) AS numeric)
- synonyms: ['Age', 'age', 'AGE']

### cdr_commun

- type: text
- level: visit
- definition: CDR Community Affairs.
- synonyms: ['CDR Community Affairs', 'cdr community affairs', 'CDR_Commun', 'cdr_commun']

### cdr_home

- type: text
- level: visit
- definition: CDR Home and Hobbies.
- synonyms: ['CDR Home and Hobbies', 'cdr home and hobbies', 'CDR_Home', 'cdr_home']

### cdr_judg

- type: text
- level: visit
- definition: CDR Judgement.
- synonyms: ['CDR Judgement', 'cdr judgement', 'CDR_Judg', 'cdr_judg']

### cdr_mem

- type: text
- level: visit
- definition: CDR Memory.
- synonyms: ['CDR Memory', 'cdr memory', 'CDR_Mem', 'cdr_mem']

### cdr_orien

- type: text
- level: visit
- definition: CDR Orientation.
- synonyms: ['CDR Orientation', 'cdr orientation', 'CDR_Orien', 'cdr_orien']

### cdr_pc

- type: text
- level: visit
- definition: CDR Personal Care.
- synonyms: ['CDR Personal Care', 'cdr personal care', 'CDR_PC', 'cdr_pc']

### cdr_total

- type: numeric
- level: visit
- definition: Score for CDR.
- synonyms: ['CDR Score', 'cdr score', 'CDR_Total', 'cdr_total']

### cerad_learning

- type: text
- level: visit
- definition: CERAD Learning Total.
- synonyms: ['CERAD Learning', 'cerad learning', 'CERAD_Learning', 'cerad_learning']

### cerad_learning_regr_t_score

- type: categorical
- level: visit
- definition: Regression-adjusted T-score for CERAD Learning.
- logic: cerad_learning_regr_t_score(@cerad_learning::int, CAST(COALESCE(FLOOR(CAST((CAST(((@cs_date) - (@dob))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @cs_date)) - (@yob))) AS numeric)::int, CASE @gender
					WHEN 'male'::text THEN 'M'::text
					WHEN 'female'::text THEN 'F'::text
					ELSE 'U'::text
					END , @edu_years )
- synonyms: ['CERAD Learning Regression T-score', 'cerad learning regression t-score', 'CERAD_Learning_regr_t_score', 'cerad_learning_regr_t_score']

### cerad_recall

- type: text
- level: visit
- definition: Cognitive screening measure for CERAD Recall total.
- synonyms: ['CERAD Recall total', 'cerad recall total', 'CERAD_Recall', 'cerad_recall']

### cerad_recall_regr_t_score

- type: numeric
- level: visit
- definition: Regression-adjusted T-score for CERAD Recall.
- logic: cerad_recall_regr_t_score(@cerad_recall::int, CAST(COALESCE(FLOOR(CAST((CAST(((@cs_date) - (@dob))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @cs_date)) - (@yob))) AS numeric)::int, @gender, @edu_years )
- synonyms: ['CERAD Recall Regression T-score', 'cerad recall regression t-score', 'CERAD_recall_regr_t_score', 'cerad_recall_regr_t_score']

### cerad_recog

- type: text
- level: visit
- definition: Cognitive screening measure for CERAD Recognition total.
- synonyms: ['CERAD Recognition total', 'cerad recognition total', 'CERAD_Recog', 'cerad_recog']

### cerad_recog_ddi_percentile

- type: categorical
- level: visit
- definition: Percentile score for CERAD Recognition in the DDI cohort.
- values:
  - M
  - F
  - U
- logic: cerad_recog_ddi_percentile(@Field1::int, CAST(COALESCE(FLOOR(CAST((CAST(((@cs_date) - (@dob))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @cs_date)) - (@yob))) AS numeric)::int, CASE @Field3
					WHEN 'male'::text THEN 'M'::text
					WHEN 'female'::text THEN 'F'::text
					ELSE 'U'::text
					END)
- synonyms: ['CERAD Recognition DDI percentile', 'cerad recognition ddi percentile', 'CERAD_recog_DDI_percentile', 'cerad_recog_ddi_percentile']

### cerad_trial1

- type: text
- level: visit
- definition: Cognitive screening measure for CERAD Trial 1 total.
- synonyms: ['CERAD Trial 1 total', 'cerad trial 1 total', 'CERAD_Trial1', 'cerad_trial1']

### cerad_trial2

- type: text
- level: visit
- definition: Cognitive screening measure for CERAD Trial 2 total.
- synonyms: ['CERAD Trial 2 total', 'cerad trial 2 total', 'CERAD_Trial2', 'cerad_trial2']

### cerad_trial3

- type: text
- level: visit
- definition: Cognitive screening measure for CERAD Trial 3 total.
- synonyms: ['CERAD Trial 3 total', 'cerad trial 3 total', 'CERAD_Trial3', 'cerad_trial3']

### clock_score

- type: numeric
- level: visit
- definition: Score for Clock Drawing Test (CDT).
- synonyms: ['CDT score', 'cdt score', 'Clock_score', 'clock_score']

### cowat_1let

- type: numeric
- level: visit
- definition: Cognitive screening measure for COWAT Letter 1 number of correct words.
- synonyms: ['COWAT Letter 1 number of correct words', 'cowat letter 1 number of correct words', 'COWAT_1Let', 'cowat_1let']

### cowat_2let

- type: numeric
- level: visit
- definition: Cognitive screening measure for COWAT Letter 2 number of correct words.
- synonyms: ['COWAT Letter 2 number of correct words', 'cowat letter 2 number of correct words', 'COWAT_2Let', 'cowat_2let']

### cowat_3let

- type: numeric
- level: visit
- definition: Cognitive screening measure for COWAT Letter 3 number of correct words.
- synonyms: ['COWAT Letter 3 number of correct words', 'cowat letter 3 number of correct words', 'COWAT_3Let', 'cowat_3let']

### cowat_regr_t_score

- type: numeric
- level: visit
- definition: Regression-adjusted T-score for COWAT.
- logic: cowat_regr_t_score(@raw, @edu)
- synonyms: ['COWAT Regression T-score', 'cowat regression t-score', 'cowat_regr_t_score']

### cowat_total

- type: numeric
- level: visit
- definition: Cognitive screening measure for COWAT Total of correct words.
- synonyms: ['COWAT Total of correct words', 'cowat total of correct words', 'COWAT_Total', 'cowat_total']

### cs_status

- type: categorical
- level: visit
- definition: Indicates the cognitive screening status of the participant based on regression-adjusted T-scores for CERAD Recall, TMTB, COWAT, and VOSP Total. A value of 0 indicates impaired cognitive screening status (T-score < 36), a value of 1 indicates normal cognitive screening status (T-score > 35), and a value of NULL indicates indeterminate cognitive screening status.
- values:
  - 0
  - 1
- logic: CASE WHEN cerad_recall_regr_t_score(@Field1::int,CAST(COALESCE(FLOOR(CAST((CAST(((@cs_date) - (@dob))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @cs_date)) - (@yob))) AS numeric)::int, @Field3, @edu ) < 36 or tmt_b_regr_t_score(@raw, CAST(COALESCE(FLOOR(CAST((CAST(((@cs_date) - (@dob))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @cs_date)) - (@yob))) AS numeric)::int, @edu, @failed_b) < 36
					or cowat_regr_t_score(@cowat, @edu) < 36 or vosp_regr_t_score(@vosp::int,CAST(COALESCE(FLOOR(CAST((CAST(((@cs_date) - (@dob))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @cs_date)) - (@yob))) AS numeric)::int) < 36 THEN 0

					WHEN cerad_recall_regr_t_score(@Field1::int,CAST(COALESCE(FLOOR(CAST((CAST(((@cs_date) - (@dob))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @cs_date)) - (@yob))) AS numeric)::int, @Field3, @edu ) > 35 or tmt_b_regr_t_score(@raw, CAST(COALESCE(FLOOR(CAST((CAST(((@cs_date) - (@dob))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @cs_date)) - (@yob))) AS numeric)::int, @edu, @failed_b) > 35
					or cowat_regr_t_score(@cowat, @edu) > 35 or vosp_regr_t_score(@vosp::int,CAST(COALESCE(FLOOR(CAST((CAST(((@cs_date) - (@dob))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @cs_date)) - (@yob))) AS numeric)::int) > 35 THEN 1 
					
					ELSE NULL END
- synonyms: ['Normal Cognitive Screening', 'normal cognitive screening', 'cs_status']

### date

- type: date
- level: visit
- definition: Date when the cognitive screening assessment was performed.
- synonyms: ['Date', 'date', 'DATE']

### label

- type: text
- level: visit
- definition: Label identifying the cognitive screening record.
- logic: COALESCE(@Field2, @Field1)
- synonyms: ['Label', 'label', 'LABEL']

### mmse_1

- type: numeric
- level: visit
- definition: MMSE item score for year.
- values:
  - 0
  - 1
- synonyms: ['MMSE year', 'mmse year', 'MMSE_1', 'mmse_1']

### mmse_10

- type: numeric
- level: visit
- definition: MMSE item score for floor.
- values:
  - 0
  - 1
- synonyms: ['MMSE floor', 'mmse floor', 'MMSE_10', 'mmse_10']

### mmse_11_num

- type: numeric
- level: visit
- definition: MMSE item score for 3 words number of repetitions.
- values:
  - 1
  - 2
  - 3
- synonyms: ['MMSE 3 words number of repetitions', 'mmse 3 words number of repetitions', 'MMSE_11_num', 'mmse_11_num']

### mmse_12

- type: numeric
- level: visit
- definition: MMSE item score for Calculation.
- values:
  - 0
  - 1
  - 2
  - 3
  - 4
  - 5
- synonyms: ['MMSE Calculation', 'mmse calculation', 'MMSE_12', 'mmse_12']

### mmse_13

- type: numeric
- level: visit
- definition: MMSE item score for Recall of 3 words.
- values:
  - 0
  - 1
  - 2
  - 3
- synonyms: ['MMSE Recall of 3 words', 'mmse recall of 3 words', 'MMSE_13', 'mmse_13']

### mmse_14

- type: numeric
- level: visit
- definition: MMSE item score for Naming of pensil.
- values:
  - 0
  - 1
- synonyms: ['MMSE Naming of pensil', 'mmse naming of pensil', 'MMSE_14', 'mmse_14']

### mmse_15

- type: numeric
- level: visit
- definition: MMSE item score for Naming of wristwatch.
- values:
  - 0
  - 1
- synonyms: ['MMSE Naming of wristwatch', 'mmse naming of wristwatch', 'MMSE_15', 'mmse_15']

### mmse_16_num

- type: numeric
- level: visit
- definition: MMSE item score for number of phrase repetitions.
- values:
  - 1
  - 2
  - 3
- synonyms: ['MMSE number of phrase repetitions', 'mmse number of phrase repetitions', 'MMSE_16_num', 'mmse_16_num']

### mmse_17

- type: numeric
- level: visit
- definition: MMSE item score for Follow three-step command.
- values:
  - 0
  - 1
  - 2
  - 3
- synonyms: ['MMSE Follow three-step command', 'mmse follow three-step command', 'MMSE_17', 'mmse_17']

### mmse_18

- type: numeric
- level: visit
- definition: MMSE item score for Written command.
- values:
  - 0
  - 1
- synonyms: ['MMSE Written command', 'mmse written command', 'MMSE_18', 'mmse_18']

### mmse_19

- type: numeric
- level: visit
- definition: MMSE item score for Written sentence.
- values:
  - 0
  - 1
- synonyms: ['MMSE Written sentence', 'mmse written sentence', 'MMSE_19', 'mmse_19']

### mmse_2

- type: numeric
- level: visit
- definition: MMSE item score for season.
- values:
  - 0
  - 1
- synonyms: ['MMSE season', 'mmse season', 'MMSE_2', 'mmse_2']

### mmse_20

- type: numeric
- level: visit
- definition: MMSE item score for Figure copy.
- values:
  - 0
  - 1
- synonyms: ['MMSE Figure copy', 'mmse figure copy', 'MMSE_20', 'mmse_20']

### mmse_3

- type: numeric
- level: visit
- definition: MMSE item score for month.
- values:
  - 0
  - 1
- synonyms: ['MMSE month', 'mmse month', 'MMSE_3', 'mmse_3']

### mmse_4

- type: numeric
- level: visit
- definition: MMSE item score for date.
- values:
  - 0
  - 1
- synonyms: ['MMSE date', 'mmse date', 'MMSE_4', 'mmse_4']

### mmse_5

- type: numeric
- level: visit
- definition: MMSE item score for week.
- values:
  - 0
  - 1
- synonyms: ['MMSE week', 'mmse week', 'MMSE_5', 'mmse_5']

### mmse_6

- type: numeric
- level: visit
- definition: MMSE item score for country.
- values:
  - 0
  - 1
- synonyms: ['MMSE country', 'mmse country', 'MMSE_6', 'mmse_6']

### mmse_7

- type: numeric
- level: visit
- definition: MMSE item score for county.
- values:
  - 0
  - 1
- synonyms: ['MMSE county', 'mmse county', 'MMSE_7', 'mmse_7']

### mmse_8

- type: numeric
- level: visit
- definition: MMSE item score for municipality.
- values:
  - 0
  - 1
- synonyms: ['MMSE municipality', 'mmse municipality', 'MMSE_8', 'mmse_8']

### mmse_9

- type: numeric
- level: visit
- definition: MMSE item score for building.
- values:
  - 0
  - 1
- synonyms: ['MMSE building', 'mmse building', 'MMSE_9', 'mmse_9']

### mmse_total

- type: text
- level: visit
- definition: Total score for MMSE.
- synonyms: ['MMSE Total Score', 'mmse total score', 'MMSE_Total', 'mmse_total']

### mmse_version

- type: text
- level: visit
- definition: MMSE version.
- values:
  - MMSE-NR
  - MMSE-NR3
- synonyms: ['MMSE version', 'mmse version', 'MMSE_version', 'mmse_version']

### moca_total

- type: numeric
- level: visit
- definition: MOCA total.
- synonyms: ['MOCA total', 'moca total', 'moca_total']

### recall_w1

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Recall word 1.
- synonyms: ['CERAD Recall word 1', 'cerad recall word 1', 'Recall_w1', 'recall_w1']

### recall_w10

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Recall word 10.
- synonyms: ['CERAD Recall word 10', 'cerad recall word 10', 'Recall_w10', 'recall_w10']

### recall_w2

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Recall word 2.
- synonyms: ['CERAD Recall word 2', 'cerad recall word 2', 'Recall_w2', 'recall_w2']

### recall_w3

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Recall word 3.
- synonyms: ['CERAD Recall word 3', 'cerad recall word 3', 'Recall_w3', 'recall_w3']

### recall_w4

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Recall word 4.
- synonyms: ['CERAD Recall word 4', 'cerad recall word 4', 'Recall_w4', 'recall_w4']

### recall_w5

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Recall word 5.
- synonyms: ['CERAD Recall word 5', 'cerad recall word 5', 'Recall_w5', 'recall_w5']

### recall_w6

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Recall word 6.
- synonyms: ['CERAD Recall word 6', 'cerad recall word 6', 'Recall_w6', 'recall_w6']

### recall_w7

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Recall word 7.
- synonyms: ['CERAD Recall word 7', 'cerad recall word 7', 'Recall_w7', 'recall_w7']

### recall_w8

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Recall word 8.
- synonyms: ['CERAD Recall word 8', 'cerad recall word 8', 'Recall_w8', 'recall_w8']

### recall_w9

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Recall word 9.
- synonyms: ['CERAD Recall word 9', 'cerad recall word 9', 'Recall_w9', 'recall_w9']

### recog_w1

- type: numeric
- level: visit
- definition: Cognitive screening measure for CERAD Recognition word 1.
- synonyms: ['CERAD Recognition word 1', 'cerad recognition word 1', 'Recog_w1', 'recog_w1']

### recog_w10

- type: numeric
- level: visit
- definition: Cognitive screening measure for CERAD Recognition word 10.
- synonyms: ['CERAD Recognition word 10', 'cerad recognition word 10', 'Recog_w10', 'recog_w10']

### recog_w11

- type: numeric
- level: visit
- definition: Cognitive screening measure for CERAD Recognition word 11.
- synonyms: ['CERAD Recognition word 11', 'cerad recognition word 11', 'Recog_w11', 'recog_w11']

### recog_w12

- type: numeric
- level: visit
- definition: Cognitive screening measure for CERAD Recognition word 12.
- synonyms: ['CERAD Recognition word 12', 'cerad recognition word 12', 'Recog_w12', 'recog_w12']

### recog_w13

- type: numeric
- level: visit
- definition: Cognitive screening measure for CERAD Recognition word 13.
- synonyms: ['CERAD Recognition word 13', 'cerad recognition word 13', 'Recog_w13', 'recog_w13']

### recog_w14

- type: numeric
- level: visit
- definition: Cognitive screening measure for CERAD Recognition word 14.
- synonyms: ['CERAD Recognition word 14', 'cerad recognition word 14', 'Recog_w14', 'recog_w14']

### recog_w15

- type: numeric
- level: visit
- definition: Cognitive screening measure for CERAD Recognition word 15.
- synonyms: ['CERAD Recognition word 15', 'cerad recognition word 15', 'Recog_w15', 'recog_w15']

### recog_w16

- type: numeric
- level: visit
- definition: Cognitive screening measure for CERAD Recognition word 16.
- synonyms: ['CERAD Recognition word 16', 'cerad recognition word 16', 'Recog_w16', 'recog_w16']

### recog_w17

- type: numeric
- level: visit
- definition: Cognitive screening measure for CERAD Recognition word 17.
- synonyms: ['CERAD Recognition word 17', 'cerad recognition word 17', 'Recog_w17', 'recog_w17']

### recog_w18

- type: numeric
- level: visit
- definition: Cognitive screening measure for CERAD Recognition word 18.
- synonyms: ['CERAD Recognition word 18', 'cerad recognition word 18', 'Recog_w18', 'recog_w18']

### recog_w19

- type: numeric
- level: visit
- definition: Cognitive screening measure for CERAD Recognition word 19.
- synonyms: ['CERAD Recognition word 19', 'cerad recognition word 19', 'Recog_w19', 'recog_w19']

### recog_w2

- type: numeric
- level: visit
- definition: Cognitive screening measure for CERAD Recognition word 2.
- synonyms: ['CERAD Recognition word 2', 'cerad recognition word 2', 'Recog_w2', 'recog_w2']

### recog_w20

- type: numeric
- level: visit
- definition: Cognitive screening measure for CERAD Recognition word 20.
- synonyms: ['CERAD Recognition word 20', 'cerad recognition word 20', 'Recog_w20', 'recog_w20']

### recog_w3

- type: numeric
- level: visit
- definition: Cognitive screening measure for CERAD Recognition word 3.
- synonyms: ['CERAD Recognition word 3', 'cerad recognition word 3', 'Recog_w3', 'recog_w3']

### recog_w4

- type: numeric
- level: visit
- definition: Cognitive screening measure for CERAD Recognition word 4.
- synonyms: ['CERAD Recognition word 4', 'cerad recognition word 4', 'Recog_w4', 'recog_w4']

### recog_w5

- type: numeric
- level: visit
- definition: Cognitive screening measure for CERAD Recognition word 5.
- synonyms: ['CERAD Recognition word 5', 'cerad recognition word 5', 'Recog_w5', 'recog_w5']

### recog_w6

- type: numeric
- level: visit
- definition: Cognitive screening measure for CERAD Recognition word 6.
- synonyms: ['CERAD Recognition word 6', 'cerad recognition word 6', 'Recog_w6', 'recog_w6']

### recog_w7

- type: numeric
- level: visit
- definition: Cognitive screening measure for CERAD Recognition word 7.
- synonyms: ['CERAD Recognition word 7', 'cerad recognition word 7', 'Recog_w7', 'recog_w7']

### recog_w8

- type: numeric
- level: visit
- definition: Cognitive screening measure for CERAD Recognition word 8.
- synonyms: ['CERAD Recognition word 8', 'cerad recognition word 8', 'Recog_w8', 'recog_w8']

### recog_w9

- type: numeric
- level: visit
- definition: Cognitive screening measure for CERAD Recognition word 9.
- synonyms: ['CERAD Recognition word 9', 'cerad recognition word 9', 'Recog_w9', 'recog_w9']

### sum_boxes

- type: text
- level: visit
- definition: Sum of points.
- synonyms: ['Sum of points', 'sum of points', 'Sum_Boxes', 'sum_boxes']

### tmt_a_regr_t_score

- type: numeric
- level: visit
- definition: Regression-adjusted T-score for TMT-A.
- logic: tmt_a_regr_t_score(@raw,  CAST(COALESCE(FLOOR(CAST((CAST(((@cs_date) - (@dob))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @cs_date)) - (@yob))) AS numeric)::int, @failed_a)
- synonyms: ['TMT-A regression T-Score', 'tmt-a regression t-score', 'tmt_a_regr_t_score']

### tmt_b_regr_t_score

- type: numeric
- level: visit
- definition: Regression-adjusted T-score for TMT-B.
- logic: tmt_b_regr_t_score(@raw,  CAST(COALESCE(FLOOR(CAST((CAST(((@cs_date) - (@dob))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @cs_date)) - (@yob))) AS numeric)::int, @edu, @failed_b)
- synonyms: ['TMT-B regression T-Score', 'tmt-b regression t-score', 'tmt_b_regr_t_score']

### tmta_failed

- type: boolean
- level: visit
- definition: Flag indicating if the patient was not able to complete TMT-A.
- synonyms: ['TMTA Failed', 'TMT-A Failed', 'tmta failed', 'tmt-a failed', 'TMTA_Failed', 'tmta_failed']

### tmta_mistake

- type: numeric
- level: visit
- definition: Number of mistakes made during TMT-A.
- synonyms: ['TMT-A Mistakes', 'TMTA Mistakes', 'tmta mistakes', 'TMTA_Mistake', 'tmta_mistake']

### tmta_sec

- type: numeric
- level: visit
- definition: Recorded seconds for completing TMT-A.
- synonyms: ['TMT-A Seconds', 'TMTA Seconds', 'tmt-a seconds', 'tmta seconds', 'TMTA_Sec', 'tmta_sec']

### tmtb_failed

- type: boolean
- level: visit
- definition: Flag indicating if the patient was not able to complete TMT-B.
- synonyms: ['TMTB Failed', 'tmtb failed', 'TMTB_Failed', 'tmtb_failed']

### tmtb_mistake

- type: numeric
- level: visit
- definition: Number of mistakes made during TMT-B.
- synonyms: ['TMTB Mistakes', 'TMT-B Mistakes', 'tmt-b mistakes', 'tmtb mistakes', 'TMTB_Mistake', 'tmtb_mistake']

### tmtb_sec

- type: numeric
- level: visit
- definition: Recorded seconds for completing TMT-B.
- synonyms: ['TMTB Seconds', 'tmt-b seconds', 'TMTB_Sec', 'tmtb_sec']

### trial1_w1

- type: boolean
- level: visit
- definition: Cognitive screening measure for Cerad Trial 1 word 1.
- synonyms: ['Cerad Trial 1 word 1', 'cerad trial 1 word 1', 'Trial1_w1', 'trial1_w1']

### trial1_w10

- type: boolean
- level: visit
- definition: Cognitive screening measure for Cerad Trial 1 word 10.
- synonyms: ['Cerad Trial 1 word 10', 'cerad trial 1 word 10', 'Trial1_w10', 'trial1_w10']

### trial1_w2

- type: boolean
- level: visit
- definition: Cognitive screening measure for Cerad Trial 1 word 2.
- synonyms: ['Cerad Trial 1 word 2', 'cerad trial 1 word 2', 'Trial1_w2', 'trial1_w2']

### trial1_w3

- type: boolean
- level: visit
- definition: Cognitive screening measure for Cerad Trial 1 word 3.
- synonyms: ['Cerad Trial 1 word 3', 'cerad trial 1 word 3', 'Trial1_w3', 'trial1_w3']

### trial1_w4

- type: boolean
- level: visit
- definition: Cognitive screening measure for Cerad Trial 1 word 4.
- synonyms: ['Cerad Trial 1 word 4', 'cerad trial 1 word 4', 'Trial1_w4', 'trial1_w4']

### trial1_w5

- type: boolean
- level: visit
- definition: Cognitive screening measure for Cerad Trial 1 word 5.
- synonyms: ['Cerad Trial 1 word 5', 'cerad trial 1 word 5', 'Trial1_w5', 'trial1_w5']

### trial1_w6

- type: boolean
- level: visit
- definition: Cognitive screening measure for Cerad Trial 1 word 6.
- synonyms: ['Cerad Trial 1 word 6', 'cerad trial 1 word 6', 'Trial1_w6', 'trial1_w6']

### trial1_w7

- type: boolean
- level: visit
- definition: Cognitive screening measure for Cerad Trial 1 word 7.
- synonyms: ['Cerad Trial 1 word 7', 'cerad trial 1 word 7', 'Trial1_w7', 'trial1_w7']

### trial1_w8

- type: boolean
- level: visit
- definition: Cognitive screening measure for Cerad Trial 1 word 8.
- synonyms: ['Cerad Trial 1 word 8', 'cerad trial 1 word 8', 'Trial1_w8', 'trial1_w8']

### trial1_w9

- type: boolean
- level: visit
- definition: Cognitive screening measure for Cerad Trial 1 word 9.
- synonyms: ['Cerad Trial 1 word 9', 'cerad trial 1 word 9', 'Trial1_w9', 'trial1_w9']

### trial2_w1

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Trial 2 word 1.
- synonyms: ['CERAD Trial 2 word 1', 'cerad trial 2 word 1', 'Trial2_w1', 'trial2_w1']

### trial2_w10

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Trial 2 word 10.
- synonyms: ['CERAD Trial 2 word 10', 'cerad trial 2 word 10', 'Trial2_w10', 'trial2_w10']

### trial2_w2

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Trial 2 word 2.
- synonyms: ['CERAD Trial 2 word 2', 'cerad trial 2 word 2', 'Trial2_w2', 'trial2_w2']

### trial2_w3

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Trial 2 word 3.
- synonyms: ['CERAD Trial 2 word 3', 'cerad trial 2 word 3', 'Trial2_w3', 'trial2_w3']

### trial2_w4

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Trial 2 word 4.
- synonyms: ['CERAD Trial 2 word 4', 'cerad trial 2 word 4', 'Trial2_w4', 'trial2_w4']

### trial2_w5

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Trial 2 word 5.
- synonyms: ['CERAD Trial 2 word 5', 'cerad trial 2 word 5', 'Trial2_w5', 'trial2_w5']

### trial2_w6

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Trial 2 word 6.
- synonyms: ['CERAD Trial 2 word 6', 'cerad trial 2 word 6', 'Trial2_w6', 'trial2_w6']

### trial2_w7

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Trial 2 word 7.
- synonyms: ['CERAD Trial 2 word 7', 'cerad trial 2 word 7', 'Trial2_w7', 'trial2_w7']

### trial2_w8

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Trial 2 word 8.
- synonyms: ['CERAD Trial 2 word 8', 'cerad trial 2 word 8', 'Trial2_w8', 'trial2_w8']

### trial2_w9

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Trial 2 word 9.
- synonyms: ['CERAD Trial 2 word 9', 'cerad trial 2 word 9', 'Trial2_w9', 'trial2_w9']

### trial3_w1

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Trial 3 word 1.
- synonyms: ['CERAD Trial 3 word 1', 'cerad trial 3 word 1', 'Trial3_w1', 'trial3_w1']

### trial3_w10

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Trial 3 word 10.
- synonyms: ['CERAD Trial 3 word 10', 'cerad trial 3 word 10', 'Trial3_w10', 'trial3_w10']

### trial3_w2

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Trial 3 word 2.
- synonyms: ['CERAD Trial 3 word 2', 'cerad trial 3 word 2', 'Trial3_w2', 'trial3_w2']

### trial3_w3

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Trial 3 word 3.
- synonyms: ['CERAD Trial 3 word 3', 'cerad trial 3 word 3', 'Trial3_w3', 'trial3_w3']

### trial3_w4

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Trial 3 word 4.
- synonyms: ['CERAD Trial 3 word 4', 'cerad trial 3 word 4', 'Trial3_w4', 'trial3_w4']

### trial3_w5

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Trial 3 word 5.
- synonyms: ['CERAD Trial 3 word 5', 'cerad trial 3 word 5', 'Trial3_w5', 'trial3_w5']

### trial3_w6

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Trial 3 word 6.
- synonyms: ['CERAD Trial 3 word 6', 'cerad trial 3 word 6', 'Trial3_w6', 'trial3_w6']

### trial3_w7

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Trial 3 word 7.
- synonyms: ['CERAD Trial 3 word 7', 'cerad trial 3 word 7', 'Trial3_w7', 'trial3_w7']

### trial3_w8

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Trial 3 word 8.
- synonyms: ['CERAD Trial 3 word 8', 'cerad trial 3 word 8', 'Trial3_w8', 'trial3_w8']

### trial3_w9

- type: boolean
- level: visit
- definition: Cognitive screening measure for CERAD Trial 3 word 9.
- synonyms: ['CERAD Trial 3 word 9', 'cerad trial 3 word 9', 'Trial3_w9', 'trial3_w9']

### vosp_1

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 1 correct.
- synonyms: ['VOSP Picture 1 correct', 'vosp picture 1 correct', 'VOSP_1', 'vosp_1']

### vosp_10

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 10 correct.
- synonyms: ['VOSP Picture 10 correct', 'vosp picture 10 correct', 'VOSP_10', 'vosp_10']

### vosp_10_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 10 answer.
- synonyms: ['VOSP Picture 10 answer', 'vosp picture 10 answer', 'VOSP_10_ans', 'vosp_10_ans']

### vosp_11

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 11 correct.
- synonyms: ['VOSP Picture 11 correct', 'vosp picture 11 correct', 'VOSP_11', 'vosp_11']

### vosp_11_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 11 answer.
- synonyms: ['VOSP Picture 11 answer', 'vosp picture 11 answer', 'VOSP_11_ans', 'vosp_11_ans']

### vosp_12

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 12 correct.
- synonyms: ['VOSP Picture 12 correct', 'vosp picture 12 correct', 'VOSP_12', 'vosp_12']

### vosp_12_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 12 answer.
- synonyms: ['VOSP Picture 12 answer', 'vosp picture 12 answer', 'VOSP_12_ans', 'vosp_12_ans']

### vosp_13

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 13 correct.
- synonyms: ['VOSP Picture 13 correct', 'vosp picture 13 correct', 'VOSP_13', 'vosp_13']

### vosp_13_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 13 answer.
- synonyms: ['VOSP Picture 13 answer', 'vosp picture 13 answer', 'VOSP_13_ans', 'vosp_13_ans']

### vosp_14

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 14 correct.
- synonyms: ['VOSP Picture 14 correct', 'vosp picture 14 correct', 'VOSP_14', 'vosp_14']

### vosp_14_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 14 answer.
- synonyms: ['VOSP Picture 14 answer', 'vosp picture 14 answer', 'VOSP_14_ans', 'vosp_14_ans']

### vosp_15

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 15 correct.
- synonyms: ['VOSP Picture 15 correct', 'vosp picture 15 correct', 'VOSP_15', 'vosp_15']

### vosp_15_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 15 answer.
- synonyms: ['VOSP Picture 15 answer', 'vosp picture 15 answer', 'VOSP_15_ans', 'vosp_15_ans']

### vosp_16

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 16 correct.
- synonyms: ['VOSP Picture 16 correct', 'vosp picture 16 correct', 'VOSP_16', 'vosp_16']

### vosp_16_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 16 answer.
- synonyms: ['VOSP Picture 16 answer', 'vosp picture 16 answer', 'VOSP_16_ans', 'vosp_16_ans']

### vosp_17

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 17 correct.
- synonyms: ['VOSP Picture 17 correct', 'vosp picture 17 correct', 'VOSP_17', 'vosp_17']

### vosp_17_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 17 answer.
- synonyms: ['VOSP Picture 17 answer', 'vosp picture 17 answer', 'VOSP_17_ans', 'vosp_17_ans']

### vosp_18

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 18 correct.
- synonyms: ['VOSP Picture 18 correct', 'vosp picture 18 correct', 'VOSP_18', 'vosp_18']

### vosp_18_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 18 answer.
- synonyms: ['VOSP Picture 18 answer', 'vosp picture 18 answer', 'VOSP_18_ans', 'vosp_18_ans']

### vosp_19

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 19 correct.
- synonyms: ['VOSP Picture 19 correct', 'vosp picture 19 correct', 'VOSP_19', 'vosp_19']

### vosp_19_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 19 answer.
- synonyms: ['VOSP Picture 19 answer', 'vosp picture 19 answer', 'VOSP_19_ans', 'vosp_19_ans']

### vosp_1_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 1 answer.
- synonyms: ['VOSP Picture 1 answer', 'vosp picture 1 answer', 'VOSP_1_ans', 'vosp_1_ans']

### vosp_2

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 2 correct.
- synonyms: ['VOSP Picture 2 correct', 'vosp picture 2 correct', 'VOSP_2', 'vosp_2']

### vosp_20

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 20 correct.
- synonyms: ['VOSP Picture 20 correct', 'vosp picture 20 correct', 'VOSP_20', 'vosp_20']

### vosp_20_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 20 answer.
- synonyms: ['VOSP Picture 20 answer', 'vosp picture 20 answer', 'VOSP_20_ans', 'vosp_20_ans']

### vosp_21

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 21 correct.
- synonyms: ['VOSP Picture 21 correct', 'vosp picture 21 correct', 'VOSP_21', 'vosp_21']

### vosp_21_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 21 answer.
- synonyms: ['VOSP Picture 21 answer', 'vosp picture 21 answer', 'VOSP_21_ans', 'vosp_21_ans']

### vosp_22

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 22 correct.
- synonyms: ['VOSP Picture 22 correct', 'vosp picture 22 correct', 'VOSP_22', 'vosp_22']

### vosp_22_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 22 answer.
- synonyms: ['VOSP Picture 22 answer', 'vosp picture 22 answer', 'VOSP_22_ans', 'vosp_22_ans']

### vosp_23

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 23 correct.
- synonyms: ['VOSP Picture 23 correct', 'vosp picture 23 correct', 'VOSP_23', 'vosp_23']

### vosp_23_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 23 answer.
- synonyms: ['VOSP Picture 23 answer', 'vosp picture 23 answer', 'VOSP_23_ans', 'vosp_23_ans']

### vosp_24

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 24 correct.
- synonyms: ['VOSP Picture 24 correct', 'vosp picture 24 correct', 'VOSP_24', 'vosp_24']

### vosp_24_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 24 answer.
- synonyms: ['VOSP Picture 24 answer', 'vosp picture 24 answer', 'VOSP_24_ans', 'vosp_24_ans']

### vosp_25

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 25 correct.
- synonyms: ['VOSP Picture 25 correct', 'vosp picture 25 correct', 'VOSP_25', 'vosp_25']

### vosp_25_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 25 answer.
- synonyms: ['VOSP Picture 25 answer', 'vosp picture 25 answer', 'VOSP_25_ans', 'vosp_25_ans']

### vosp_26

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 26 correct.
- synonyms: ['VOSP Picture 26 correct', 'vosp picture 26 correct', 'VOSP_26', 'vosp_26']

### vosp_26_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 26 answer.
- synonyms: ['VOSP Picture 26 answer', 'vosp picture 26 answer', 'VOSP_26_ans', 'vosp_26_ans']

### vosp_27

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 27 correct.
- synonyms: ['VOSP Picture 27 correct', 'vosp picture 27 correct', 'VOSP_27', 'vosp_27']

### vosp_27_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 27 answer.
- synonyms: ['VOSP Picture 27 answer', 'vosp picture 27 answer', 'VOSP_27_ans', 'vosp_27_ans']

### vosp_28

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 28 correct.
- synonyms: ['VOSP Picture 28 correct', 'vosp picture 28 correct', 'VOSP_28', 'vosp_28']

### vosp_28_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 28 answer.
- synonyms: ['VOSP Picture 28 answer', 'vosp picture 28 answer', 'VOSP_28_ans', 'vosp_28_ans']

### vosp_29

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 29 correct.
- synonyms: ['VOSP Picture 29 correct', 'vosp picture 29 correct', 'VOSP_29', 'vosp_29']

### vosp_29_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 29 answer.
- synonyms: ['VOSP Picture 29 answer', 'vosp picture 29 answer', 'VOSP_29_ans', 'vosp_29_ans']

### vosp_2_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 2 answer.
- synonyms: ['VOSP Picture 2 answer', 'vosp picture 2 answer', 'VOSP_2_ans', 'vosp_2_ans']

### vosp_3

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 3 correct.
- synonyms: ['VOSP Picture 3 correct', 'vosp picture 3 correct', 'VOSP_3', 'vosp_3']

### vosp_30

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 30 correct.
- synonyms: ['VOSP Picture 30 correct', 'vosp picture 30 correct', 'VOSP_30', 'vosp_30']

### vosp_30_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 30 answer.
- synonyms: ['VOSP Picture 30 answer', 'vosp picture 30 answer', 'VOSP_30_ans', 'vosp_30_ans']

### vosp_3_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 3 answer.
- synonyms: ['VOSP Picture 3 answer', 'vosp picture 3 answer', 'VOSP_3_ans', 'vosp_3_ans']

### vosp_4

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 4 correct.
- synonyms: ['VOSP Picture 4 correct', 'vosp picture 4 correct', 'VOSP_4', 'vosp_4']

### vosp_4_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 4 answer.
- synonyms: ['VOSP Picture 4 answer', 'vosp picture 4 answer', 'VOSP_4_ans', 'vosp_4_ans']

### vosp_5

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 5 correct.
- synonyms: ['VOSP Picture 5 correct', 'vosp picture 5 correct', 'VOSP_5', 'vosp_5']

### vosp_5_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 5 answer.
- synonyms: ['VOSP Picture 5 answer', 'vosp picture 5 answer', 'VOSP_5_ans', 'vosp_5_ans']

### vosp_6

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 6 correct.
- synonyms: ['VOSP Picture 6 correct', 'vosp picture 6 correct', 'VOSP_6', 'vosp_6']

### vosp_6_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 6 answer.
- synonyms: ['VOSP Picture 6 answer', 'vosp picture 6 answer', 'VOSP_6_ans', 'vosp_6_ans']

### vosp_7

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 7 correct.
- synonyms: ['VOSP Picture 7 correct', 'vosp picture 7 correct', 'VOSP_7', 'vosp_7']

### vosp_7_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 7 answer.
- synonyms: ['VOSP Picture 7 answer', 'vosp picture 7 answer', 'VOSP_7_ans', 'vosp_7_ans']

### vosp_8

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 8 correct.
- synonyms: ['VOSP Picture 8 correct', 'vosp picture 8 correct', 'VOSP_8', 'vosp_8']

### vosp_8_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 8 answer.
- synonyms: ['VOSP Picture 8 answer', 'vosp picture 8 answer', 'VOSP_8_ans', 'vosp_8_ans']

### vosp_9

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 9 correct.
- synonyms: ['VOSP Picture 9 correct', 'vosp picture 9 correct', 'VOSP_9', 'vosp_9']

### vosp_9_ans

- type: text
- level: visit
- definition: Cognitive screening measure for VOSP Picture 9 answer.
- synonyms: ['VOSP Picture 9 answer', 'vosp picture 9 answer', 'VOSP_9_ans', 'vosp_9_ans']

### vosp_regr_t_score

- type: numeric
- level: visit
- definition: Regression-adjusted T-score for VOSP.
- logic: vosp_regr_t_score(@raw::int, CAST(COALESCE(FLOOR(CAST((CAST(((@cs_date) - (@dob))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @cs_date)) - (@yob))) AS numeric)::int)
- synonyms: ['VOSP regression T-Score', 'vosp regression t-score', 'vosp_regr_t_score']

### vosp_total

- type: numeric
- level: visit
- definition: Total score for VOSP.
- synonyms: ['VOSP Total Score', 'vosp total score', 'VOSP_Total', 'vosp_total']
