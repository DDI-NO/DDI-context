# Domain: phyex

## Variables

### age

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- logic: CAST(COALESCE(FLOOR(CAST((CAST(((@Field1) - (@Field2))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @Field1)) - (@Field3))) AS numeric)
- synonyms: ['Age', 'age', 'AGE']

### aus_carot

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['aus_carot', 'aus carot', 'AUS_CAROT']

### aus_hear

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['aus_hear', 'aus hear', 'AUS_HEAR']

### aus_pulm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['aus_pulm', 'aus pulm', 'AUS_PULM']

### bmi

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['bmi', 'BMI', 'Bmi']

### bp_0m_dias

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['bp_0m_dias', 'bp 0m dias', 'BP_0m_DIAS']

### bp_0m_sys

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['bp_0m_sys', 'bp 0m sys', 'BP_0m_SYS']

### bp_1m_dias

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['bp_1m_dias', 'bp 1m dias', 'BP_1M_DIAS']

### bp_1m_sys

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['bp_1m_sys', 'bp 1m sys', 'BP_1M_SYS']

### bp_3m_dias

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['bp_3m_dias', 'bp 3m dias', 'BP_3M_DIAS']

### bp_3m_sys

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['bp_3m_sys', 'bp 3m sys', 'BP_3M_SYS']

### bp_recum_dias

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['bp_recum_dias', 'bp recum dias', 'BP_RECUM_DIAS']

### bp_recum_sys

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['bp_recum_sys', 'bp recum sys', 'BP_RECUM_SYS']

### bradycardia

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['bradycardia', 'Bradycardia', 'BRADYCARDIA']

### coordina

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['coordina', 'COORDINA', 'Coordina']

### cranial

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['cranial', 'CRANIAL', 'Cranial']

### date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Date', 'date', 'DATE']

### hear

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['hear', 'HEAR', 'Hear']

### height

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['height', 'HEIGHT', 'Height']

### label

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- logic: COALESCE(@Field2, @Field1)
- synonyms: ['Label', 'label', 'LABEL']

### lost_kg

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['lost_kg', 'lost kg', 'Lost Kg', 'LOST_KG']

### mod_updrs

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['mod_updrs', 'mod updrs', 'MOD_UPDRS']

### motor

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['motor', 'MOTOR', 'Motor']

### ortho_hypotension

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['ortho_hypotension', 'ortho hypotension', 'Ortho Hypotension', 'ORTHO_HYPOTENSION']

### palp_abd

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['palp_abd', 'palp abd', 'PALP_ABD']

### park_med_hours

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['park_med_hours', 'park med hours', 'PARK_MED_HOURS']

### posture_gait

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['posture_gait', 'posture gait', 'POSTURE_GAIT']

### primitive

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['primitive', 'PRIMITIVE', 'Primitive']

### pulse

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['pulse', 'PULSE', 'Pulse']

### pulse_0m

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['pulse_0m', 'pulse 0m', 'PULSE_0m']

### pulse_1m

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['pulse_1m', 'pulse 1m', 'PULSE_1m']

### pulse_3m

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['pulse_3m', 'pulse 3m', 'PULSE_3m']

### pulse_recum

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['pulse_recum', 'pulse recum', 'PULSE_recum']

### pulse_reg

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['pulse_reg', 'pulse reg', 'PULSE_REG']

### reflex

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['reflex', 'REFLEX', 'Reflex']

### sensor

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['sensor', 'SENSOR', 'Sensor']

### sign_cnsdisease

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['sign_cnsdisease', 'sign cnsdisease', 'SIGN_CNSDISEASE']

### signs_periphneuro

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['signs_periphneuro', 'signs periphneuro', 'SIGNS_PERIPHNEURO']

### smell

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['smell', 'SMELL', 'Smell']

### timedup

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['timedup', 'TIMEDUP', 'Timedup']

### tonus

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['tonus', 'TONUS', 'Tonus']

### u_actiont_lhand

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_actiont_lhand', 'u actiont lhand', 'U_ACTIONT_LHAND']

### u_actiont_rhand

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_actiont_rhand', 'u actiont rhand', 'U_ACTIONT_RHAND']

### u_althand_l

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_althand_l', 'u althand l', 'U_ALTHAND_L']

### u_althand_r

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_althand_r', 'u althand r', 'U_ALTHAND_R']

### u_arising

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_arising', 'u arising', 'U_ARISING']

### u_bradyk

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_bradyk', 'u bradyk', 'U_BRADYK']

### u_facial

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_facial', 'u facial', 'U_FACIAL']

### u_fingertap_l

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_fingertap_l', 'u fingertap l', 'U_FINGERTAP_L']

### u_fingertap_r

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_fingertap_r', 'u fingertap r', 'U_FINGERTAP_R']

### u_gait

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_gait', 'u gait', 'U_GAIT']

### u_handmov_l

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_handmov_l', 'u handmov l', 'U_HANDMOV_L']

### u_handmov_r

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_handmov_r', 'u handmov r', 'U_HANDMOV_R']

### u_leg_l

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_leg_l', 'u leg l', 'U_LEG_L']

### u_leg_r

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_leg_r', 'u leg r', 'U_LEG_R']

### u_posture

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_posture', 'u posture', 'U_POSTURE']

### u_pull

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_pull', 'u pull', 'U_PULL']

### u_restt_face

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_restt_face', 'u restt face', 'U_RESTT_FACE']

### u_restt_lfoot

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_restt_lfoot', 'u restt lfoot', 'U_RESTT_LFOOT']

### u_restt_lhand

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_restt_lhand', 'u restt lhand', 'U_RESTT_LHAND']

### u_restt_rfoot

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_restt_rfoot', 'u restt rfoot', 'U_RESTT_RFOOT']

### u_restt_rhand

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_restt_rhand', 'u restt rhand', 'U_RESTT_RHAND']

### u_rigid_larm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_rigid_larm', 'u rigid larm', 'U_RIGID_LARM']

### u_rigid_lleg

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_rigid_lleg', 'u rigid lleg', 'U_RIGID_LLEG']

### u_rigid_neck

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_rigid_neck', 'u rigid neck', 'U_RIGID_NECK']

### u_rigid_rarm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_rigid_rarm', 'u rigid rarm', 'U_RIGID_RARM']

### u_rigid_rleg

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_rigid_rleg', 'u rigid rleg', 'U_RIGID_RLEG']

### u_speech

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['u_speech', 'u speech', 'U_SPEECH']

### updrs_tot

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['updrs_tot', 'updrs tot', 'UPDRS_TOT']

### vision

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['vision', 'VISION', 'Vision']

### weight

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['weight', 'WEIGHT', 'Weight']

### weightloss

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['weightloss', 'Weightloss', 'WEIGHTLOSS']
