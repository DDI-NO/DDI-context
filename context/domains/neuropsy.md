# Domain: neuropsy

## Variables

### age

- type: numeric
- level: visit
- definition: Participant age at the time of the neuropsychology assessment.
- logic: CAST(COALESCE(FLOOR(CAST((CAST(((@Field1) - (@Field2))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @Field1)) - (@Field3))) AS numeric)
- synonyms: ['Age', 'age', 'AGE']

### bnt_bnt_score

- type: numeric
- level: visit
- definition: Raw score for BNT - Standard Form.
- synonyms: ['bnt_score', 'bnt score', 'BNT_BNT_SCORE', 'bnt_bnt_score']

### bnt_bnt_t

- type: text
- level: visit
- definition: T-score for BNT - Standard Form.
- synonyms: ['bnt_t', 'bnt t', 'BNT_BNT_T', 'bnt_bnt_t']

### bnt_short_score

- type: numeric
- level: visit
- definition: Raw score for BNT - Short form.
- synonyms: ['short_score', 'short score', 'BNT_SHORT_SCORE', 'bnt_short_score']

### brief_inf_inf_bri

- type: text
- level: visit
- definition: Raw score for BRIEF Inf - Behavioral Regulation Index (BRI).
- synonyms: ['inf_BRI', 'inf_bri', 'inf BRI', 'inf bri', 'BRIEF_INF_INF_BRI', 'brief_inf_inf_bri']

### brief_inf_inf_bri_t

- type: text
- level: visit
- definition: T-score for BRIEF Inf - Behavioral Regulation Index (BRI).
- synonyms: ['inf_BRI_t', 'inf_bri_t', 'inf BRI t', 'inf bri t', 'BRIEF_INF_INF_BRI_T', 'brief_inf_inf_bri_t']

### brief_inf_inf_em_control

- type: text
- level: visit
- definition: Raw score for BRIEF Inf - Emotional Control.
- synonyms: ['inf_Em_control', 'inf_em_control', 'inf Em control', 'inf em control', 'BRIEF_INF_INF_EM_CONTROL', 'brief_inf_inf_em_control']

### brief_inf_inf_em_control_t

- type: text
- level: visit
- definition: T-score for BRIEF Inf - Emotional Control.
- synonyms: ['inf_Em_control_t', 'inf_em_control_t', 'inf Em control t', 'inf em control t', 'BRIEF_INF_INF_EM_CONTROL_T', 'brief_inf_inf_em_control_t']

### brief_inf_inf_inhibit

- type: text
- level: visit
- definition: Raw score for BRIEF Inf - Inhibition.
- synonyms: ['inf_Inhibit', 'inf_inhibit', 'inf Inhibit', 'inf inhibit', 'BRIEF_INF_INF_INHIBIT', 'brief_inf_inf_inhibit']

### brief_inf_inf_inhibit_t

- type: text
- level: visit
- definition: T-score for BRIEF Inf - Inhibition.
- synonyms: ['inf_Inhibit_t', 'inf_inhibit_t', 'inf Inhibit t', 'inf inhibit t', 'BRIEF_INF_INF_INHIBIT_T', 'brief_inf_inf_inhibit_t']

### brief_inf_inf_initiate

- type: text
- level: visit
- definition: Raw score for BRIEF Inf - Initiate.
- synonyms: ['inf_initiate', 'inf initiate', 'BRIEF_INF_INF_INITIATE', 'brief_inf_inf_initiate']

### brief_inf_inf_initiate_t

- type: text
- level: visit
- definition: T-score for BRIEF Inf - Initiate.
- synonyms: ['inf_initiate_t', 'inf initiate t', 'BRIEF_INF_INF_INITIATE_T', 'brief_inf_inf_initiate_t']

### brief_inf_inf_org_gec

- type: text
- level: visit
- definition: Raw score for BRIEF Inf - Global Executive Composite.
- synonyms: ['inf_Org_GEC', 'inf_org_gec', 'inf Org GEC', 'inf org gec', 'BRIEF_INF_INF_ORG_GEC', 'brief_inf_inf_org_gec']

### brief_inf_inf_org_gec_t

- type: text
- level: visit
- definition: T-score for BRIEF Inf - Global Executive Composite.
- synonyms: ['inf_Org_GEC_t', 'inf_org_gec_t', 'inf Org GEC t', 'inf org gec t', 'BRIEF_INF_INF_ORG_GEC_T', 'brief_inf_inf_org_gec_t']

### brief_inf_inf_org_materials

- type: text
- level: visit
- definition: Raw score for BRIEF Inf - Organization of Materials.
- synonyms: ['inf_Org_Materials', 'inf_org_materials', 'inf Org Materials', 'inf org materials', 'BRIEF_INF_INF_ORG_MATERIALS', 'brief_inf_inf_org_materials']

### brief_inf_inf_org_materials_t

- type: text
- level: visit
- definition: T-score for BRIEF Inf - Organization of Materials.
- synonyms: ['inf_Org_Materials_t', 'inf_org_materials_t', 'inf Org Materials t', 'inf org materials t', 'BRIEF_INF_INF_ORG_MATERIALS_T', 'brief_inf_inf_org_materials_t']

### brief_inf_inf_org_mi

- type: text
- level: visit
- definition: Raw score for BRIEF Inf - Metacognition Index (MI).
- synonyms: ['inf_Org_MI', 'inf_org_mi', 'inf Org MI', 'inf org mi', 'BRIEF_INF_INF_ORG_MI', 'brief_inf_inf_org_mi']

### brief_inf_inf_org_mi_t

- type: text
- level: visit
- definition: T-score for BRIEF Inf - Metacognition Index (MI).
- synonyms: ['inf_Org_MI_t', 'inf_org_mi_t', 'inf Org MI t', 'inf org mi t', 'BRIEF_INF_INF_ORG_MI_T', 'brief_inf_inf_org_mi_t']

### brief_inf_inf_plan

- type: text
- level: visit
- definition: Raw score for BRIEF Inf - Planning.
- synonyms: ['inf_plan', 'inf plan', 'BRIEF_INF_INF_PLAN', 'brief_inf_inf_plan']

### brief_inf_inf_plan_t

- type: text
- level: visit
- definition: T-score for BRIEF Inf - Planning.
- synonyms: ['inf_plan_t', 'inf plan t', 'BRIEF_INF_INF_PLAN_T', 'brief_inf_inf_plan_t']

### brief_inf_inf_selfmonitor

- type: text
- level: visit
- definition: Raw score for BRIEF Inf - Self-Monitoring.
- synonyms: ['inf_SelfMonitor', 'inf_selfmonitor', 'inf SelfMonitor', 'inf selfmonitor', 'BRIEF_INF_INF_SELFMONITOR', 'brief_inf_inf_selfmonitor']

### brief_inf_inf_selfmonitor_t

- type: text
- level: visit
- definition: T-score for BRIEF Inf - Self-Monitoring.
- synonyms: ['inf_SelfMonitor_t', 'inf_selfmonitor_t', 'inf SelfMonitor t', 'inf selfmonitor t', 'BRIEF_INF_INF_SELFMONITOR_T', 'brief_inf_inf_selfmonitor_t']

### brief_inf_inf_shift

- type: text
- level: visit
- definition: Raw score for BRIEF Inf - Cognitive Shift.
- synonyms: ['inf_Shift', 'inf_shift', 'inf Shift', 'inf shift', 'BRIEF_INF_INF_SHIFT', 'brief_inf_inf_shift']

### brief_inf_inf_shift_t

- type: text
- level: visit
- definition: T-score for BRIEF Inf - Cognitive Shift.
- synonyms: ['inf_Shift_t', 'inf_shift_t', 'inf Shift t', 'inf shift t', 'BRIEF_INF_INF_SHIFT_T', 'brief_inf_inf_shift_t']

### brief_inf_inf_taskmonitor

- type: text
- level: visit
- definition: Raw score for BRIEF Inf - Tast Monitoring.
- synonyms: ['inf_TaskMonitor', 'inf_taskmonitor', 'inf TaskMonitor', 'inf taskmonitor', 'BRIEF_INF_INF_TASKMONITOR', 'brief_inf_inf_taskmonitor']

### brief_inf_inf_taskmonitor_t

- type: text
- level: visit
- definition: T-score for BRIEF Inf - Tast Monitoring.
- synonyms: ['inf_TaskMonitor_t', 'inf_taskmonitor_t', 'inf TaskMonitor t', 'inf taskmonitor t', 'BRIEF_INF_INF_TASKMONITOR_T', 'brief_inf_inf_taskmonitor_t']

### brief_inf_inf_wm

- type: text
- level: visit
- definition: Raw score for BRIEF Inf - Working Memory.
- synonyms: ['inf_WM', 'inf_wm', 'inf WM', 'inf wm', 'BRIEF_INF_INF_WM', 'brief_inf_inf_wm']

### brief_inf_inf_wm_t

- type: text
- level: visit
- definition: T-score for BRIEF Inf - Working Memory.
- synonyms: ['inf_WM_t', 'inf_wm_t', 'inf WM t', 'inf wm t', 'BRIEF_INF_INF_WM_T', 'brief_inf_inf_wm_t']

### brief_self_self_bri

- type: text
- level: visit
- definition: Raw score for BRIEF Self - Behavioral Regulation Index (BRI).
- synonyms: ['self_BRI', 'self_bri', 'self BRI', 'self bri', 'BRIEF_SELF_SELF_BRI', 'brief_self_self_bri']

### brief_self_self_bri_t

- type: text
- level: visit
- definition: T-score for BRIEF Self - Behavioral Regulation Index (BRI).
- synonyms: ['self_BRI_t', 'self_bri_t', 'self BRI t', 'self bri t', 'BRIEF_SELF_SELF_BRI_T', 'brief_self_self_bri_t']

### brief_self_self_em_control

- type: text
- level: visit
- definition: Raw score for BRIEF Self - Emotional Control.
- synonyms: ['self_Em_control', 'self_em_control', 'self Em control', 'self em control', 'BRIEF_SELF_SELF_EM_CONTROL', 'brief_self_self_em_control']

### brief_self_self_em_control_t

- type: text
- level: visit
- definition: T-score for BRIEF Self - Emotional Control.
- synonyms: ['self_Em_control_t', 'self_em_control_t', 'self Em control t', 'self em control t', 'BRIEF_SELF_SELF_EM_CONTROL_T', 'brief_self_self_em_control_t']

### brief_self_self_inhibit

- type: text
- level: visit
- definition: Raw score for BRIEF Self - Inhibition.
- synonyms: ['self_Inhibit', 'self_inhibit', 'self Inhibit', 'self inhibit', 'BRIEF_SELF_SELF_INHIBIT', 'brief_self_self_inhibit']

### brief_self_self_inhibit_t

- type: text
- level: visit
- definition: T-score for BRIEF Self - Inhibition.
- synonyms: ['self_Inhibit_t', 'self_inhibit_t', 'self Inhibit t', 'self inhibit t', 'BRIEF_SELF_SELF_INHIBIT_T', 'brief_self_self_inhibit_t']

### brief_self_self_initiate

- type: text
- level: visit
- definition: Raw score for BRIEF Self - Initiate.
- synonyms: ['self_initiate', 'self initiate', 'BRIEF_SELF_SELF_INITIATE', 'brief_self_self_initiate']

### brief_self_self_initiate_t

- type: text
- level: visit
- definition: T-score for BRIEF Self - Initiate.
- synonyms: ['self_initiate_t', 'self initiate t', 'BRIEF_SELF_SELF_INITIATE_T', 'brief_self_self_initiate_t']

### brief_self_self_org_gec

- type: text
- level: visit
- definition: Raw score for BRIEF Self - Global Executive Composite.
- synonyms: ['self_Org_GEC', 'self_org_gec', 'self Org GEC', 'self org gec', 'BRIEF_SELF_SELF_ORG_GEC', 'brief_self_self_org_gec']

### brief_self_self_org_gec_t

- type: text
- level: visit
- definition: T-score for BRIEF Self - Global Executive Composite.
- synonyms: ['self_Org_GEC_t', 'self_org_gec_t', 'self Org GEC t', 'self org gec t', 'BRIEF_SELF_SELF_ORG_GEC_T', 'brief_self_self_org_gec_t']

### brief_self_self_org_materials

- type: text
- level: visit
- definition: Raw score for BRIEF Self - Organization of Materials.
- synonyms: ['self_Org_Materials', 'self_org_materials', 'self Org Materials', 'self org materials', 'BRIEF_SELF_SELF_ORG_MATERIALS', 'brief_self_self_org_materials']

### brief_self_self_org_materials_t

- type: text
- level: visit
- definition: T-score for BRIEF Self - Organization of Materials.
- synonyms: ['self_Org_Materials_t', 'self_org_materials_t', 'self Org Materials t', 'self org materials t', 'BRIEF_SELF_SELF_ORG_MATERIALS_T', 'brief_self_self_org_materials_t']

### brief_self_self_org_mi

- type: text
- level: visit
- definition: Raw score for BRIEF Self - Metacognition Index (MI).
- synonyms: ['self_Org_MI', 'self_org_mi', 'self Org MI', 'self org mi', 'BRIEF_SELF_SELF_ORG_MI', 'brief_self_self_org_mi']

### brief_self_self_org_mi_t

- type: text
- level: visit
- definition: T-score for BRIEF Self - Metacognition Index (MI).
- synonyms: ['self_Org_MI_t', 'self_org_mi_t', 'self Org MI t', 'self org mi t', 'BRIEF_SELF_SELF_ORG_MI_T', 'brief_self_self_org_mi_t']

### brief_self_self_plan

- type: text
- level: visit
- definition: Raw score for BRIEF Self - Planning.
- synonyms: ['self_plan', 'self plan', 'BRIEF_SELF_SELF_PLAN', 'brief_self_self_plan']

### brief_self_self_plan_t

- type: text
- level: visit
- definition: T-score for BRIEF Self - Planning.
- synonyms: ['self_plan_t', 'self plan t', 'BRIEF_SELF_SELF_PLAN_T', 'brief_self_self_plan_t']

### brief_self_self_selfmonitor

- type: text
- level: visit
- definition: Raw score for BRIEF Self - Self-Monitoring.
- synonyms: ['self_SelfMonitor', 'self_selfmonitor', 'self SelfMonitor', 'self selfmonitor', 'BRIEF_SELF_SELF_SELFMONITOR', 'brief_self_self_selfmonitor']

### brief_self_self_selfmonitor_t

- type: text
- level: visit
- definition: T-score for BRIEF Self - Self-Monitoring.
- synonyms: ['self_SelfMonitor_t', 'self_selfmonitor_t', 'self SelfMonitor t', 'self selfmonitor t', 'BRIEF_SELF_SELF_SELFMONITOR_T', 'brief_self_self_selfmonitor_t']

### brief_self_self_shift

- type: text
- level: visit
- definition: Raw score for BRIEF Self - Cognitive Shift.
- synonyms: ['self_Shift', 'self_shift', 'self Shift', 'self shift', 'BRIEF_SELF_SELF_SHIFT', 'brief_self_self_shift']

### brief_self_self_shift_t

- type: text
- level: visit
- definition: T-score for BRIEF Self - Cognitive Shift.
- synonyms: ['self_Shift_t', 'self_shift_t', 'self Shift t', 'self shift t', 'BRIEF_SELF_SELF_SHIFT_T', 'brief_self_self_shift_t']

### brief_self_self_taskmonitor

- type: text
- level: visit
- definition: Raw score for BRIEF Self - Tast Monitoring.
- synonyms: ['self_TaskMonitor', 'self_taskmonitor', 'self TaskMonitor', 'self taskmonitor', 'BRIEF_SELF_SELF_TASKMONITOR', 'brief_self_self_taskmonitor']

### brief_self_self_taskmonitor_t

- type: text
- level: visit
- definition: T-score for BRIEF Self - Tast Monitoring.
- synonyms: ['self_TaskMonitor_t', 'self_taskmonitor_t', 'self TaskMonitor t', 'self taskmonitor t', 'BRIEF_SELF_SELF_TASKMONITOR_T', 'brief_self_self_taskmonitor_t']

### brief_self_self_wm

- type: text
- level: visit
- definition: Raw score for BRIEF Self - Working Memory.
- synonyms: ['self_WM', 'self_wm', 'self WM', 'self wm', 'BRIEF_SELF_SELF_WM', 'brief_self_self_wm']

### brief_self_self_wm_t

- type: text
- level: visit
- definition: T-score for BRIEF Self - Working Memory.
- synonyms: ['self_WM_t', 'self_wm_t', 'self WM t', 'self wm t', 'BRIEF_SELF_SELF_WM_T', 'brief_self_self_wm_t']

### cwit_stroop1

- type: text
- level: visit
- definition: Raw score for CWIT - Color Naming raw score in seconds.
- synonyms: ['Stroop1', 'stroop1', 'CWIT_STROOP1', 'cwit_stroop1']

### cwit_stroop1_t

- type: text
- level: visit
- definition: T-score for CWIT - Color Naming.
- synonyms: ['Stroop1_t', 'stroop1_t', 'Stroop1 t', 'stroop1 t', 'CWIT_STROOP1_T', 'cwit_stroop1_t']

### cwit_stroop2

- type: text
- level: visit
- definition: Neuropsychology assessment measure for CWIT - Color Reading score in seconds.
- synonyms: ['Stroop2', 'stroop2', 'CWIT_STROOP2', 'cwit_stroop2']

### cwit_stroop2_t

- type: text
- level: visit
- definition: T-score for CWIT - Color Reading.
- synonyms: ['Stroop2_t', 'stroop2_t', 'Stroop2 t', 'stroop2 t', 'CWIT_STROOP2_T', 'cwit_stroop2_t']

### cwit_stroop3

- type: text
- level: visit
- definition: Raw score for CWIT - Inhibition raw score in seconds.
- synonyms: ['Stroop3', 'stroop3', 'CWIT_STROOP3', 'cwit_stroop3']

### cwit_stroop3_t

- type: text
- level: visit
- definition: T-score for CWIT - Inhibition.
- synonyms: ['Stroop3_t', 'stroop3_t', 'Stroop3 t', 'stroop3 t', 'CWIT_STROOP3_T', 'cwit_stroop3_t']

### cwit_stroop3corrected

- type: text
- level: visit
- definition: Neuropsychology assessment measure for CWIT - Inhibition Corrected error.
- synonyms: ['Stroop3corrected', 'stroop3corrected', 'CWIT_STROOP3CORRECTED', 'cwit_stroop3corrected']

### cwit_stroop3uncorrected

- type: text
- level: visit
- definition: Neuropsychology assessment measure for CWIT - Inhibition Uncorrected error.
- synonyms: ['Stroop3uncorrected', 'stroop3uncorrected', 'CWIT_STROOP3UNCORRECTED', 'cwit_stroop3uncorrected']

### cwit_stroop4

- type: text
- level: visit
- definition: Raw score for CWIT - Inhibition/Switching raw score in seconds.
- synonyms: ['Stroop4', 'stroop4', 'CWIT_STROOP4', 'cwit_stroop4']

### cwit_stroop4_t

- type: text
- level: visit
- definition: T-score for CWIT - Inhibition/Switching.
- synonyms: ['Stroop4_t', 'stroop4_t', 'Stroop4 t', 'stroop4 t', 'CWIT_STROOP4_T', 'cwit_stroop4_t']

### cwit_stroop4corrected

- type: text
- level: visit
- definition: Neuropsychology assessment measure for CWIT - Inhibition/Switching error.
- synonyms: ['Stroop4corrected', 'stroop4corrected', 'CWIT_STROOP4CORRECTED', 'cwit_stroop4corrected']

### cwit_stroop4uncorrected

- type: text
- level: visit
- definition: Neuropsychology assessment measure for CWIT - Inhibition/Switching Uncorrected error.
- synonyms: ['Stroop4uncorrected', 'stroop4uncorrected', 'CWIT_STROOP4UNCORRECTED', 'cwit_stroop4uncorrected']

### date

- type: date
- level: visit
- definition: Date when the neuropsychology assessment was performed.
- synonyms: ['Date', 'date', 'DATE']

### dft_design_fluency1

- type: text
- level: visit
- definition: Raw score for DFT - Condition 1.
- synonyms: ['Design_fluency1', 'design_fluency1', 'Design fluency1', 'design fluency1', 'DFT_DESIGN_FLUENCY1', 'dft_design_fluency1']

### dft_design_fluency1_t

- type: text
- level: visit
- definition: T-score for DFT - Condition 1.
- synonyms: ['Design_fluency1_t', 'design_fluency1_t', 'Design fluency1 t', 'design fluency1 t', 'DFT_DESIGN_FLUENCY1_T', 'dft_design_fluency1_t']

### dft_design_fluency2

- type: text
- level: visit
- definition: Raw score for DFT - Condition 2.
- synonyms: ['Design_fluency2', 'design_fluency2', 'Design fluency2', 'design fluency2', 'DFT_DESIGN_FLUENCY2', 'dft_design_fluency2']

### dft_design_fluency2_t

- type: text
- level: visit
- definition: T-score for DFT - Condition 2.
- synonyms: ['Design_fluency2_t', 'design_fluency2_t', 'Design fluency2 t', 'design fluency2 t', 'DFT_DESIGN_FLUENCY2_T', 'dft_design_fluency2_t']

### dft_design_fluency3

- type: text
- level: visit
- definition: Raw score for DFT - Condition 3.
- synonyms: ['Design_fluency3', 'design_fluency3', 'Design fluency3', 'design fluency3', 'DFT_DESIGN_FLUENCY3', 'dft_design_fluency3']

### dft_design_fluency3_t

- type: text
- level: visit
- definition: T-score for DFT - Condition 3.
- synonyms: ['Design_fluency3_t', 'design_fluency3_t', 'Design fluency3 t', 'design fluency3 t', 'DFT_DESIGN_FLUENCY3_T', 'dft_design_fluency3_t']

### dft_df_tot_repeated1

- type: text
- level: visit
- definition: Raw score for DFT - Total Repeated Designs.
- synonyms: ['Df_Tot_Repeated1', 'df_tot_repeated1', 'Df Tot Repeated1', 'df tot repeated1', 'DFT_DF_TOT_REPEATED1', 'dft_df_tot_repeated1']

### dft_df_tot_repeated1_t

- type: text
- level: visit
- definition: T-score for DFT - Total Repeated Designs.
- synonyms: ['Df_Tot_Repeated1_t', 'df_tot_repeated1_t', 'Df Tot Repeated1 t', 'df tot repeated1 t', 'DFT_DF_TOT_REPEATED1_T', 'dft_df_tot_repeated1_t']

### dft_df_tot_setloss1

- type: text
- level: visit
- definition: Raw score for DFT - Total Set loss.
- synonyms: ['Df_Tot_Setloss1', 'df_tot_setloss1', 'Df Tot Setloss1', 'df tot setloss1', 'DFT_DF_TOT_SETLOSS1', 'dft_df_tot_setloss1']

### dft_df_tot_setloss1_t

- type: text
- level: visit
- definition: T-score for DFT - Total Set loss.
- synonyms: ['Df_Tot_Setloss1_t', 'df_tot_setloss1_t', 'Df Tot Setloss1 t', 'df tot setloss1 t', 'DFT_DF_TOT_SETLOSS1_T', 'dft_df_tot_setloss1_t']

### fingertapping_tap_dominant

- type: text
- level: visit
- definition: Raw score for fingertapping - Dominant Hand.
- synonyms: ['Tap_dominant', 'tap_dominant', 'Tap dominant', 'tap dominant', 'FINGERTAPPING_TAP_DOMINANT', 'fingertapping_tap_dominant']

### fingertapping_tap_dominant_t

- type: text
- level: visit
- definition: T-score for fingertapping - Dominant Hand.
- synonyms: ['Tap_dominant_t', 'tap_dominant_t', 'Tap dominant t', 'tap dominant t', 'FINGERTAPPING_TAP_DOMINANT_T', 'fingertapping_tap_dominant_t']

### fingertapping_tap_non_dominant

- type: text
- level: visit
- definition: Raw score for fingertapping - Non Dominant Hand.
- synonyms: ['Tap_non_dominant', 'tap_non_dominant', 'Tap non dominant', 'tap non dominant', 'FINGERTAPPING_TAP_NON_DOMINANT', 'fingertapping_tap_non_dominant']

### fingertapping_tap_non_dominant_t

- type: text
- level: visit
- definition: T-score for fingertapping - Non Dominant Hand.
- synonyms: ['Tap_non_dominant_t', 'tap_non_dominant_t', 'Tap non dominant t', 'tap non dominant t', 'FINGERTAPPING_TAP_NON_DOMINANT_T', 'fingertapping_tap_non_dominant_t']

### gpt_pegs_dominant

- type: text
- level: visit
- definition: Neuropsychology assessment measure for GPT - Dominant Hand time in seconds.
- synonyms: ['Pegs_dominant', 'pegs_dominant', 'Pegs dominant', 'pegs dominant', 'GPT_PEGS_DOMINANT', 'gpt_pegs_dominant']

### gpt_pegs_dominant_t

- type: text
- level: visit
- definition: T-score for GPT - Dominant Hand.
- synonyms: ['Pegs_dominant_t', 'pegs_dominant_t', 'Pegs dominant t', 'pegs dominant t', 'GPT_PEGS_DOMINANT_T', 'gpt_pegs_dominant_t']

### gpt_pegs_non_dominant

- type: text
- level: visit
- definition: Neuropsychology assessment measure for GPT - Non Dominant Hand time in seconds.
- synonyms: ['Pegs_non_dominant', 'pegs_non_dominant', 'Pegs non dominant', 'pegs non dominant', 'GPT_PEGS_NON_DOMINANT', 'gpt_pegs_non_dominant']

### gpt_pegs_non_dominant_t

- type: text
- level: visit
- definition: T-score for GPT - Non Dominant Hand.
- synonyms: ['Pegs_non_dominant_t', 'pegs_non_dominant_t', 'Pegs non dominant t', 'pegs non dominant t', 'GPT_PEGS_NON_DOMINANT_T', 'gpt_pegs_non_dominant_t']

### hrb_seashore_1

- type: text
- level: visit
- definition: Raw score for HRB -.
- synonyms: ['Seashore_1', 'seashore_1', 'Seashore 1', 'seashore 1', 'HRB_SEASHORE_1', 'hrb_seashore_1']

### hrb_seashore_1_t

- type: text
- level: visit
- definition: T-score for HRB -.
- synonyms: ['Seashore_1_t', 'seashore_1_t', 'Seashore 1 t', 'seashore 1 t', 'HRB_SEASHORE_1_T', 'hrb_seashore_1_t']

### matrix_reasoning_matrix_reasoning_commment

- type: text
- level: visit
- definition: Neuropsychology assessment measure for Matrix Reasoning - Comment.
- synonyms: ['matrix_reasoning_commment', 'matrix reasoning commment', 'MATRIX_REASONING_MATRIX_REASONING_COMMMENT', 'matrix_reasoning_matrix_reasoning_commment']

### matrix_reasoning_matrix_score

- type: numeric
- level: visit
- definition: Raw score for Matrix Reasoning -.
- synonyms: ['matrix_score', 'matrix score', 'MATRIX_REASONING_MATRIX_SCORE', 'matrix_reasoning_matrix_score']

### matrix_reasoning_matrix_score_t

- type: numeric
- level: visit
- definition: T-score for Matrix Reasoning -.
- synonyms: ['matrix_score_t', 'matrix score t', 'MATRIX_REASONING_MATRIX_SCORE_T', 'matrix_reasoning_matrix_score_t']

### ravlt_a1

- type: text
- level: visit
- definition: Raw score for RAVLT - Trial A1.
- synonyms: ['A1', 'a1', 'RAVLT_A1', 'ravlt_a1']

### ravlt_a1_5

- type: text
- level: visit
- definition: Raw score for RAVLT - Trial A1 trough A5.
- synonyms: ['A1_5', 'a1_5', 'A1 5', 'a1 5', 'RAVLT_A1_5', 'ravlt_a1_5']

### ravlt_a1_5_t

- type: text
- level: visit
- definition: T-score for RAVLT - Trial A1 trough A5.
- synonyms: ['A1_5_t', 'a1_5_t', 'A1 5 t', 'a1 5 t', 'RAVLT_A1_5_T', 'ravlt_a1_5_t']

### ravlt_a1_t

- type: text
- level: visit
- definition: T-score for RAVLT - Trial A1.
- synonyms: ['A1_t', 'a1_t', 'A1 t', 'a1 t', 'RAVLT_A1_T', 'ravlt_a1_t']

### ravlt_a2

- type: text
- level: visit
- definition: Raw score for RAVLT - Trial A2.
- synonyms: ['A2', 'a2', 'RAVLT_A2', 'ravlt_a2']

### ravlt_a2_t

- type: text
- level: visit
- definition: T-score for RAVLT - Trial A2.
- synonyms: ['A2_t', 'a2_t', 'A2 t', 'a2 t', 'RAVLT_A2_T', 'ravlt_a2_t']

### ravlt_a3

- type: text
- level: visit
- definition: Raw score for RAVLT - Trial A3.
- synonyms: ['A3', 'a3', 'RAVLT_A3', 'ravlt_a3']

### ravlt_a3_t

- type: text
- level: visit
- definition: T-score for RAVLT - Trial A3.
- synonyms: ['A3_t', 'a3_t', 'A3 t', 'a3 t', 'RAVLT_A3_T', 'ravlt_a3_t']

### ravlt_a4

- type: text
- level: visit
- definition: Raw score for RAVLT - Trial A4.
- synonyms: ['A4', 'a4', 'RAVLT_A4', 'ravlt_a4']

### ravlt_a4_t

- type: text
- level: visit
- definition: T-score for RAVLT - Trial A4.
- synonyms: ['A4_t', 'a4_t', 'A4 t', 'a4 t', 'RAVLT_A4_T', 'ravlt_a4_t']

### ravlt_a5

- type: text
- level: visit
- definition: Raw score for RAVLT - Trial A5.
- synonyms: ['A5', 'a5', 'RAVLT_A5', 'ravlt_a5']

### ravlt_a5_t

- type: text
- level: visit
- definition: T-score for RAVLT - Trial A5.
- synonyms: ['A5_t', 'a5_t', 'A5 t', 'a5 t', 'RAVLT_A5_T', 'ravlt_a5_t']

### ravlt_a6

- type: text
- level: visit
- definition: Raw score for RAVLT - Immediate Recall.
- synonyms: ['A6', 'a6', 'RAVLT_A6', 'ravlt_a6']

### ravlt_a6_t

- type: text
- level: visit
- definition: T-score for RAVLT - Immediate Recall.
- synonyms: ['A6_t', 'a6_t', 'A6 t', 'a6 t', 'RAVLT_A6_T', 'ravlt_a6_t']

### ravlt_a7

- type: text
- level: visit
- definition: Raw score for RAVLT - Delayed recall.
- synonyms: ['A7', 'a7', 'RAVLT_A7', 'ravlt_a7']

### ravlt_a7_t

- type: text
- level: visit
- definition: T-score for RAVLT - Delayed recall.
- synonyms: ['A7_t', 'a7_t', 'A7 t', 'a7 t', 'RAVLT_A7_T', 'ravlt_a7_t']

### ravlt_b

- type: text
- level: visit
- definition: Raw score for RAVLT - Trial B.
- synonyms: ['B', 'b', 'RAVLT_B', 'ravlt_b']

### ravlt_b_t

- type: text
- level: visit
- definition: T-score for RAVLT - Trial B.
- synonyms: ['B_t', 'b_t', 'B t', 'b t', 'RAVLT_B_T', 'ravlt_b_t']

### ravlt_recog_false_positive

- type: text
- level: visit
- definition: Neuropsychology assessment measure for RAVLT - Recognition false positives.
- synonyms: ['recog_false_positive', 'recog false positive', 'RAVLT_RECOG_FALSE_POSITIVE', 'ravlt_recog_false_positive']

### ravlt_recognition

- type: text
- level: visit
- definition: Raw score for RAVLT - Recognition.
- synonyms: ['recognition', 'RAVLT_RECOGNITION', 'ravlt_recognition']

### ravlt_recognition_t

- type: text
- level: visit
- definition: T-score for RAVLT - Recognition.
- synonyms: ['recognition_t', 'recognition t', 'RAVLT_RECOGNITION_T', 'ravlt_recognition_t']

### rcft_copy

- type: text
- level: visit
- definition: Raw score for RCFT - Figure Copy.
- synonyms: ['copy', 'RCFT_COPY', 'rcft_copy']

### rcft_thirty_min

- type: text
- level: visit
- definition: Raw score for RCFT - Delayed Recall.
- synonyms: ['thirty_min', 'thirty min', 'RCFT_THIRTY_MIN', 'rcft_thirty_min']

### rcft_thirty_min_t

- type: text
- level: visit
- definition: T-score for RCFT - Delayed Recall.
- synonyms: ['thirty_min_t', 'thirty min t', 'RCFT_THIRTY_MIN_T', 'rcft_thirty_min_t']

### rcft_three_min

- type: text
- level: visit
- definition: Raw score for RCFT - Immediate Recall.
- synonyms: ['three_min', 'three min', 'RCFT_THREE_MIN', 'rcft_three_min']

### rcft_three_min_t

- type: text
- level: visit
- definition: T-score for RCFT - Immediate Recall.
- synonyms: ['three_min_t', 'three min t', 'RCFT_THREE_MIN_T', 'rcft_three_min_t']

### rcft_time

- type: text
- level: visit
- definition: Neuropsychology assessment measure for RCFT - Copy time in seconds.
- synonyms: ['time', 'RCFT_TIME', 'rcft_time']

### scl90r_scl90r1

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 1. Headaches.
- synonyms: ['SCL90R1', 'scl90r1', 'SCL90R_SCL90R1', 'scl90r_scl90r1']

### scl90r_scl90r10

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 10. Worried about sloppiness or carelessness.
- synonyms: ['SCL90R10', 'scl90r10', 'SCL90R_SCL90R10', 'scl90r_scl90r10']

### scl90r_scl90r11

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 11. Feeling easily annoyed or irritated.
- synonyms: ['SCL90R11', 'scl90r11', 'SCL90R_SCL90R11', 'scl90r_scl90r11']

### scl90r_scl90r12

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 12. Pains in heart or chest.
- synonyms: ['SCL90R12', 'scl90r12', 'SCL90R_SCL90R12', 'scl90r_scl90r12']

### scl90r_scl90r13

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 13. Feeling afraid in open spaces or on the streets.
- synonyms: ['SCL90R13', 'scl90r13', 'SCL90R_SCL90R13', 'scl90r_scl90r13']

### scl90r_scl90r14

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 14. Feeling low in energy or slowed down.
- synonyms: ['SCL90R14', 'scl90r14', 'SCL90R_SCL90R14', 'scl90r_scl90r14']

### scl90r_scl90r15

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 15. Thoughts of ending your life.
- synonyms: ['SCL90R15', 'scl90r15', 'SCL90R_SCL90R15', 'scl90r_scl90r15']

### scl90r_scl90r16

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 16. Hearing voices that other people do not hear.
- synonyms: ['SCL90R16', 'scl90r16', 'SCL90R_SCL90R16', 'scl90r_scl90r16']

### scl90r_scl90r17

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 17. Trembling.
- synonyms: ['SCL90R17', 'scl90r17', 'SCL90R_SCL90R17', 'scl90r_scl90r17']

### scl90r_scl90r18

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 18. Feeling that most people cannot be trusted.
- synonyms: ['SCL90R18', 'scl90r18', 'SCL90R_SCL90R18', 'scl90r_scl90r18']

### scl90r_scl90r19

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 19. Poor appetite.
- synonyms: ['SCL90R19', 'scl90r19', 'SCL90R_SCL90R19', 'scl90r_scl90r19']

### scl90r_scl90r2

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 2. Nervousness or shakiness inside.
- synonyms: ['SCL90R2', 'scl90r2', 'SCL90R_SCL90R2', 'scl90r_scl90r2']

### scl90r_scl90r20

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 20. Crying easily.
- synonyms: ['SCL90R20', 'scl90r20', 'SCL90R_SCL90R20', 'scl90r_scl90r20']

### scl90r_scl90r21

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 21. Feeling shy or uneasy with the opposite sex.
- synonyms: ['SCL90R21', 'scl90r21', 'SCL90R_SCL90R21', 'scl90r_scl90r21']

### scl90r_scl90r22

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 22. Feeling of being trapped or caught.
- synonyms: ['SCL90R22', 'scl90r22', 'SCL90R_SCL90R22', 'scl90r_scl90r22']

### scl90r_scl90r23

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 23. Suddenly scared for no reason.
- synonyms: ['SCL90R23', 'scl90r23', 'SCL90R_SCL90R23', 'scl90r_scl90r23']

### scl90r_scl90r24

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 24. Temper outbursts that you could not control.
- synonyms: ['SCL90R24', 'scl90r24', 'SCL90R_SCL90R24', 'scl90r_scl90r24']

### scl90r_scl90r25

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 25. Feeling afraid to go out of your house alone.
- synonyms: ['SCL90R25', 'scl90r25', 'SCL90R_SCL90R25', 'scl90r_scl90r25']

### scl90r_scl90r26

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 26. Blaming yourself for things.
- synonyms: ['SCL90R26', 'scl90r26', 'SCL90R_SCL90R26', 'scl90r_scl90r26']

### scl90r_scl90r27

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 27. Pains in lower back.
- synonyms: ['SCL90R27', 'scl90r27', 'SCL90R_SCL90R27', 'scl90r_scl90r27']

### scl90r_scl90r28

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 28. Feeling blocked in getting things done.
- synonyms: ['SCL90R28', 'scl90r28', 'SCL90R_SCL90R28', 'scl90r_scl90r28']

### scl90r_scl90r29

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 29. Feeling lonely.
- synonyms: ['SCL90R29', 'scl90r29', 'SCL90R_SCL90R29', 'scl90r_scl90r29']

### scl90r_scl90r3

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 3. Unwanted thoughts, words, or ideas that won't leave your mind.
- synonyms: ['SCL90R3', 'scl90r3', 'SCL90R_SCL90R3', 'scl90r_scl90r3']

### scl90r_scl90r30

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 30. Feeling blue.
- synonyms: ['SCL90R30', 'scl90r30', 'SCL90R_SCL90R30', 'scl90r_scl90r30']

### scl90r_scl90r31

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 31. Worrying too much about things.
- synonyms: ['SCL90R31', 'scl90r31', 'SCL90R_SCL90R31', 'scl90r_scl90r31']

### scl90r_scl90r32

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 32. Feeling no interest in things.
- synonyms: ['SCL90R32', 'scl90r32', 'SCL90R_SCL90R32', 'scl90r_scl90r32']

### scl90r_scl90r33

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 33. Feeling fearful.
- synonyms: ['SCL90R33', 'scl90r33', 'SCL90R_SCL90R33', 'scl90r_scl90r33']

### scl90r_scl90r34

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 34. Your feelings being easily hurt.
- synonyms: ['SCL90R34', 'scl90r34', 'SCL90R_SCL90R34', 'scl90r_scl90r34']

### scl90r_scl90r35

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 35. Other people being aware of your private thoughts.
- synonyms: ['SCL90R35', 'scl90r35', 'SCL90R_SCL90R35', 'scl90r_scl90r35']

### scl90r_scl90r36

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 36. Feeling others do not understand you or are unsympathetic.
- synonyms: ['SCL90R36', 'scl90r36', 'SCL90R_SCL90R36', 'scl90r_scl90r36']

### scl90r_scl90r37

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 37. Feeling that people are unfriendly or dislike you.
- synonyms: ['SCL90R37', 'scl90r37', 'SCL90R_SCL90R37', 'scl90r_scl90r37']

### scl90r_scl90r38

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 38. Having to do things very slowly to insure correctness.
- synonyms: ['SCL90R38', 'scl90r38', 'SCL90R_SCL90R38', 'scl90r_scl90r38']

### scl90r_scl90r39

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 39. Heart pounding or racing.
- synonyms: ['SCL90R39', 'scl90r39', 'SCL90R_SCL90R39', 'scl90r_scl90r39']

### scl90r_scl90r4

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 4. Faintness or dizziness.
- synonyms: ['SCL90R4', 'scl90r4', 'SCL90R_SCL90R4', 'scl90r_scl90r4']

### scl90r_scl90r40

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 40. Nausea or upset stomach.
- synonyms: ['SCL90R40', 'scl90r40', 'SCL90R_SCL90R40', 'scl90r_scl90r40']

### scl90r_scl90r41

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 41. Feeling inferior to others.
- synonyms: ['SCL90R41', 'scl90r41', 'SCL90R_SCL90R41', 'scl90r_scl90r41']

### scl90r_scl90r42

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 42. Soreness of your muscles.
- synonyms: ['SCL90R42', 'scl90r42', 'SCL90R_SCL90R42', 'scl90r_scl90r42']

### scl90r_scl90r43

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 43. Feeling that you are watched or talked about by others.
- synonyms: ['SCL90R43', 'scl90r43', 'SCL90R_SCL90R43', 'scl90r_scl90r43']

### scl90r_scl90r44

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 44. Trouble falling asleep.
- synonyms: ['SCL90R44', 'scl90r44', 'SCL90R_SCL90R44', 'scl90r_scl90r44']

### scl90r_scl90r45

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 45. Having to check and double-check what you do.
- synonyms: ['SCL90R45', 'scl90r45', 'SCL90R_SCL90R45', 'scl90r_scl90r45']

### scl90r_scl90r46

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 46. Difficulty making decisions.
- synonyms: ['SCL90R46', 'scl90r46', 'SCL90R_SCL90R46', 'scl90r_scl90r46']

### scl90r_scl90r47

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 47. Feeling afraid to travel on buses, subways, trains.
- synonyms: ['SCL90R47', 'scl90r47', 'SCL90R_SCL90R47', 'scl90r_scl90r47']

### scl90r_scl90r48

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 48. Trouble getting your breath.
- synonyms: ['SCL90R48', 'scl90r48', 'SCL90R_SCL90R48', 'scl90r_scl90r48']

### scl90r_scl90r49

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 49. Hot or cold spells.
- synonyms: ['SCL90R49', 'scl90r49', 'SCL90R_SCL90R49', 'scl90r_scl90r49']

### scl90r_scl90r5

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 5. Loss of sexual interest or pleasure.
- synonyms: ['SCL90R5', 'scl90r5', 'SCL90R_SCL90R5', 'scl90r_scl90r5']

### scl90r_scl90r50

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 50. Having to avoid certain things, places, or activities because they frighten you.
- synonyms: ['SCL90R50', 'scl90r50', 'SCL90R_SCL90R50', 'scl90r_scl90r50']

### scl90r_scl90r51

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 51. Your mind going blank.
- synonyms: ['SCL90R51', 'scl90r51', 'SCL90R_SCL90R51', 'scl90r_scl90r51']

### scl90r_scl90r52

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 52. Numbness or tingling in parts of your body.
- synonyms: ['SCL90R52', 'scl90r52', 'SCL90R_SCL90R52', 'scl90r_scl90r52']

### scl90r_scl90r53

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 53. A lump in your throat.
- synonyms: ['SCL90R53', 'scl90r53', 'SCL90R_SCL90R53', 'scl90r_scl90r53']

### scl90r_scl90r54

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 54. Feeling hopeless about the future.
- synonyms: ['SCL90R54', 'scl90r54', 'SCL90R_SCL90R54', 'scl90r_scl90r54']

### scl90r_scl90r55

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 55. Trouble concentrating.
- synonyms: ['SCL90R55', 'scl90r55', 'SCL90R_SCL90R55', 'scl90r_scl90r55']

### scl90r_scl90r56

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 56. Feeling weak in parts of your body.
- synonyms: ['SCL90R56', 'scl90r56', 'SCL90R_SCL90R56', 'scl90r_scl90r56']

### scl90r_scl90r57

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 57. Feeling tense or keyed up.
- synonyms: ['SCL90R57', 'scl90r57', 'SCL90R_SCL90R57', 'scl90r_scl90r57']

### scl90r_scl90r58

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 58. Heavy feelings in your arms or legs.
- synonyms: ['SCL90R58', 'scl90r58', 'SCL90R_SCL90R58', 'scl90r_scl90r58']

### scl90r_scl90r59

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 59. Thoughts of death or dying.
- synonyms: ['SCL90R59', 'scl90r59', 'SCL90R_SCL90R59', 'scl90r_scl90r59']

### scl90r_scl90r6

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 6. Feeling critical of others.
- synonyms: ['SCL90R6', 'scl90r6', 'SCL90R_SCL90R6', 'scl90r_scl90r6']

### scl90r_scl90r60

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 60. Overeating.
- synonyms: ['SCL90R60', 'scl90r60', 'SCL90R_SCL90R60', 'scl90r_scl90r60']

### scl90r_scl90r61

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 61. Feeling uneasy when people are watching or talking about you.
- synonyms: ['SCL90R61', 'scl90r61', 'SCL90R_SCL90R61', 'scl90r_scl90r61']

### scl90r_scl90r62

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 62. Having thoughts that are not your own.
- synonyms: ['SCL90R62', 'scl90r62', 'SCL90R_SCL90R62', 'scl90r_scl90r62']

### scl90r_scl90r63

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 63. Having urges to beat, injure, or harm someone.
- synonyms: ['SCL90R63', 'scl90r63', 'SCL90R_SCL90R63', 'scl90r_scl90r63']

### scl90r_scl90r64

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 64. Awakening in the early morning.
- synonyms: ['SCL90R64', 'scl90r64', 'SCL90R_SCL90R64', 'scl90r_scl90r64']

### scl90r_scl90r65

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 65. Having to repeat the same actions such as touching, counting, washing.
- synonyms: ['SCL90R65', 'scl90r65', 'SCL90R_SCL90R65', 'scl90r_scl90r65']

### scl90r_scl90r66

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 66. Sleep that is restless or disturbed.
- synonyms: ['SCL90R66', 'scl90r66', 'SCL90R_SCL90R66', 'scl90r_scl90r66']

### scl90r_scl90r67

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 67. Having urges to break or smash things.
- synonyms: ['SCL90R67', 'scl90r67', 'SCL90R_SCL90R67', 'scl90r_scl90r67']

### scl90r_scl90r68

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 68. Having ideas or beliefs that others do not share.
- synonyms: ['SCL90R68', 'scl90r68', 'SCL90R_SCL90R68', 'scl90r_scl90r68']

### scl90r_scl90r69

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 69. Feeling very self-conscious with others.
- synonyms: ['SCL90R69', 'scl90r69', 'SCL90R_SCL90R69', 'scl90r_scl90r69']

### scl90r_scl90r7

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 7. The idea that someone else can control your thoughts.
- synonyms: ['SCL90R7', 'scl90r7', 'SCL90R_SCL90R7', 'scl90r_scl90r7']

### scl90r_scl90r70

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 70. Feeling uneasy in crowds, such as shopping or at a movie.
- synonyms: ['SCL90R70', 'scl90r70', 'SCL90R_SCL90R70', 'scl90r_scl90r70']

### scl90r_scl90r71

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 71. Feeling everything is an effort.
- synonyms: ['SCL90R71', 'scl90r71', 'SCL90R_SCL90R71', 'scl90r_scl90r71']

### scl90r_scl90r72

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 72. Spells of terror or panic.
- synonyms: ['SCL90R72', 'scl90r72', 'SCL90R_SCL90R72', 'scl90r_scl90r72']

### scl90r_scl90r73

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 73. Feeling uncomfortable about eating or drinking in public.
- synonyms: ['SCL90R73', 'scl90r73', 'SCL90R_SCL90R73', 'scl90r_scl90r73']

### scl90r_scl90r74

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 74. Getting into frequent arguments.
- synonyms: ['SCL90R74', 'scl90r74', 'SCL90R_SCL90R74', 'scl90r_scl90r74']

### scl90r_scl90r75

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 75. Feeling nervous when you are left alone.
- synonyms: ['SCL90R75', 'scl90r75', 'SCL90R_SCL90R75', 'scl90r_scl90r75']

### scl90r_scl90r76

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 76. Others not giving you proper credit for your achievements.
- synonyms: ['SCL90R76', 'scl90r76', 'SCL90R_SCL90R76', 'scl90r_scl90r76']

### scl90r_scl90r77

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 77. Feeling lonely even when you are with people.
- synonyms: ['SCL90R77', 'scl90r77', 'SCL90R_SCL90R77', 'scl90r_scl90r77']

### scl90r_scl90r78

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 78. Feeling so restless you couldn't sit still.
- synonyms: ['SCL90R78', 'scl90r78', 'SCL90R_SCL90R78', 'scl90r_scl90r78']

### scl90r_scl90r79

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 79. Feelings of worthlessness.
- synonyms: ['SCL90R79', 'scl90r79', 'SCL90R_SCL90R79', 'scl90r_scl90r79']

### scl90r_scl90r8

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 8. Feeling others are to blame for most of your troubles.
- synonyms: ['SCL90R8', 'scl90r8', 'SCL90R_SCL90R8', 'scl90r_scl90r8']

### scl90r_scl90r80

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 80. Feeling that familiar things are strange or unreal.
- synonyms: ['SCL90R80', 'scl90r80', 'SCL90R_SCL90R80', 'scl90r_scl90r80']

### scl90r_scl90r81

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 81. Shouting or throwing things.
- synonyms: ['SCL90R81', 'scl90r81', 'SCL90R_SCL90R81', 'scl90r_scl90r81']

### scl90r_scl90r82

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 82. Feeling afraid you will faint in public.
- synonyms: ['SCL90R82', 'scl90r82', 'SCL90R_SCL90R82', 'scl90r_scl90r82']

### scl90r_scl90r83

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 83. Feeling that people will take advantage of you if you let them.
- synonyms: ['SCL90R83', 'scl90r83', 'SCL90R_SCL90R83', 'scl90r_scl90r83']

### scl90r_scl90r84

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 84. Having thoughts about sex that bother you a lot.
- synonyms: ['SCL90R84', 'scl90r84', 'SCL90R_SCL90R84', 'scl90r_scl90r84']

### scl90r_scl90r85

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 85. The idea that you should be punished for your sins.
- synonyms: ['SCL90R85', 'scl90r85', 'SCL90R_SCL90R85', 'scl90r_scl90r85']

### scl90r_scl90r86

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 86. Feeling pushed to get things done.
- synonyms: ['SCL90R86', 'scl90r86', 'SCL90R_SCL90R86', 'scl90r_scl90r86']

### scl90r_scl90r87

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 87. The idea that something serious is wrong with your body.
- synonyms: ['SCL90R87', 'scl90r87', 'SCL90R_SCL90R87', 'scl90r_scl90r87']

### scl90r_scl90r88

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 88. Never feeling close to another person.
- synonyms: ['SCL90R88', 'scl90r88', 'SCL90R_SCL90R88', 'scl90r_scl90r88']

### scl90r_scl90r89

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 89. Feelings of guilt.
- synonyms: ['SCL90R89', 'scl90r89', 'SCL90R_SCL90R89', 'scl90r_scl90r89']

### scl90r_scl90r9

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 9. Trouble remembering things.
- synonyms: ['SCL90R9', 'scl90r9', 'SCL90R_SCL90R9', 'scl90r_scl90r9']

### scl90r_scl90r90

- type: text
- level: visit
- definition: Neuropsychology assessment measure for SCL90 R - 90. The idea that something is wrong with your mind.
- synonyms: ['SCL90R90', 'scl90r90', 'SCL90R_SCL90R90', 'scl90r_scl90r90']

### wc_wc_score

- type: numeric
- level: visit
- definition: Raw score for WC -.
- synonyms: ['wc_score', 'wc score', 'WC_WC_SCORE', 'wc_wc_score']

### wc_wc_score_t

- type: numeric
- level: visit
- definition: T-score for WC -.
- synonyms: ['wc_score_t', 'wc score t', 'WC_WC_SCORE_T', 'wc_wc_score_t']

### wdsc_coding

- type: text
- level: visit
- definition: Raw score for WDSC -.
- synonyms: ['Coding', 'coding', 'WDSC_CODING', 'wdsc_coding']

### wdsc_coding_t

- type: text
- level: visit
- definition: T-score for WDSC -.
- synonyms: ['Coding_t', 'coding_t', 'Coding t', 'coding t', 'WDSC_CODING_T', 'wdsc_coding_t']

### wms_log_m1

- type: text
- level: visit
- definition: Raw score for WMS - Logical Memory Immediate Recall.
- synonyms: ['log_m1', 'log m1', 'WMS_LOG_M1', 'wms_log_m1']

### wms_log_m1p

- type: text
- level: visit
- definition: Percentile score for WMS - Logical Memory Immediate Recall.
- synonyms: ['log_m1p', 'log m1p', 'WMS_LOG_M1P', 'wms_log_m1p']

### wms_log_m2

- type: text
- level: visit
- definition: Raw score for WMS - Logical Memory Delayed Recall.
- synonyms: ['log_m2', 'log m2', 'WMS_LOG_M2', 'wms_log_m2']

### wms_log_m2p

- type: text
- level: visit
- definition: Percentile score for WMS - Logical Memory Delayed Recall.
- synonyms: ['log_m2p', 'log m2p', 'WMS_LOG_M2P', 'wms_log_m2p']

### wnls_letter_score

- type: numeric
- level: visit
- definition: Raw score for WNLS -.
- synonyms: ['letter_score', 'letter score', 'WNLS_LETTER_SCORE', 'wnls_letter_score']

### wnls_letter_t

- type: text
- level: visit
- definition: T-score for WNLS -.
- synonyms: ['letter_t', 'letter t', 'WNLS_LETTER_T', 'wnls_letter_t']
