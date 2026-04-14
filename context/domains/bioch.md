# Domain: bioch

## Variables

### age

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- logic: CAST(COALESCE(FLOOR(CAST((CAST(((@Field1) - (@Field2))AS FLOAT4)/365) AS
         numeric)),FLOOR((EXTRACT(YEAR FROM @Field1)) - (@Field3))) AS numeric)
- synonyms: ['Age', 'age', 'AGE']

### bl_alat

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-ALAT', 's-alat', 'Bl_ALAT', 'bl_alat']

### bl_alatnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-ALAT within normal value', 's-alat within normal value', 'Bl_ALATNorm', 'bl_alatnorm']

### bl_albcorrca

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Ca, albumin corrected', 's-ca, albumin corrected', 'Bl_AlbcorrCa', 'bl_albcorrca']

### bl_albcorrcanorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Ca, albumin corrected within normal value', 's-ca, albumin corrected within normal value', 'Bl_AlbcorrCaNorm', 'bl_albcorrcanorm']

### bl_albumin

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Albumin', 's-albumin', 'Bl_Albumin', 'bl_albumin']

### bl_albuminnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Albumin within normal value', 's-albumin within normal value', 'Bl_AlbuminNorm', 'bl_albuminnorm']

### bl_alp

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-ALP', 's-alp', 'Bl_ALP', 'bl_alp']

### bl_alpnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-ALP within normal value', 's-alp within normal value', 'Bl_ALPNorm', 'bl_alpnorm']

### bl_apoe

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['B-ApoE-genotype', 'b-apoe-genotype', 'Bl_ApoE', 'bl_apoe']

### bl_cdt

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CDT', 'cdt', 'Bl_CDT', 'bl_cdt']

### bl_cdtnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CDT within normal value', 'cdt within normal value', 'Bl_CDTNorm', 'bl_cdtnorm']

### bl_crp

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-CRP (mg/L)', 's-crp (mg/l)', 'Bl_CRP', 'bl_crp']

### bl_crpnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-CRP (mg/L) within normal value', 's-crp (mg/l) within normal value', 'Bl_CRPNorm', 'bl_crpnorm']

### bl_diffnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['B-Diff.count within normal value', 'b-diff.count within normal value', 'Bl_DiffNorm', 'bl_diffnorm']

### bl_ferritin

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Ferritin', 's-ferritin', 'Bl_Ferritin', 'bl_ferritin']

### bl_ferritinnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Ferritin within normal value', 's-ferritin within normal value', 'Bl_FerritinNorm', 'bl_ferritinnorm']

### bl_folat

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Folat nmol/L', 's-folat nmol/l', 'Bl_Folat', 'bl_folat']

### bl_folatnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Folat nmol/L within normal value', 's-folat nmol/l within normal value', 'Bl_FolatNorm', 'bl_folatnorm']

### bl_ft4

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-fT4', 's-ft4', 'Bl_fT4', 'bl_ft4']

### bl_ft4norm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-fT4 within normal value', 's-ft4 within normal value', 'Bl_fT4Norm', 'bl_ft4norm']

### bl_gfr

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['GFR', 'gfr', 'Bl_GFR', 'bl_gfr']

### bl_gfrnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['GFR within normal value', 'gfr within normal value', 'Bl_GFRNorm', 'bl_gfrnorm']

### bl_glu

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Glucose mmol/L', 's-glucose mmol/l', 'Bl_Glu', 'bl_glu']

### bl_glunorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Glucose mmol/L within normal value', 's-glucose mmol/l within normal value', 'Bl_GluNorm', 'bl_glunorm']

### bl_hb

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['B-Hemoglobin g/dL', 'b-hemoglobin g/dl', 'Bl_Hb', 'bl_hb']

### bl_hba1c

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['B-HbA1C percentage', 'b-hba1c percentage', 'Bl_HbA1c', 'bl_hba1c']

### bl_hba1cnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['B-HbA1C within normal value', 'b-hba1c within normal value', 'Bl_HbA1cNorm', 'bl_hba1cnorm']

### bl_hbnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['B-Hemoglobin within normal value', 'b-hemoglobin within normal value', 'Bl_HbNorm', 'bl_hbnorm']

### bl_hct

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['B-Hematocrit', 'b-hematocrit', 'Bl_Hct', 'bl_hct']

### bl_hctnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['B-Hematocrit within normal value', 'b-hematocrit within normal value', 'Bl_HctNorm', 'bl_hctnorm']

### bl_hdl

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-HDL', 's-hdl', 'Bl_HDL', 'bl_hdl']

### bl_hdlnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-HDL within normal value', 's-hdl within normal value', 'Bl_HDLNorm', 'bl_hdlnorm']

### bl_homocyst

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Homocystein', 's-homocystein', 'Bl_Homocyst', 'bl_homocyst']

### bl_homocystnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Homocystein within normal value', 's-homocystein within normal value', 'Bl_HomocystNorm', 'bl_homocystnorm']

### bl_k

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-K', 's-k', 'Bl_K', 'bl_k']

### bl_knorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-K within normal value', 's-k within normal value', 'Bl_KNorm', 'bl_knorm']

### bl_kreatinin

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Kreatinin', 's-kreatinin', 'Bl_Kreatinin', 'bl_kreatinin']

### bl_kreatininnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Kreatinin within normal value', 's-kreatinin within normal value', 'Bl_KreatininNorm', 'bl_kreatininnorm']

### bl_ldl

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-LDL', 's-ldl', 'Bl_LDL', 'bl_ldl']

### bl_ldlnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-LDL within normal value', 's-ldl within normal value', 'Bl_LDLNorm', 'bl_ldlnorm']

### bl_leukoc

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['B-Leukocytes', 'b-leukocytes', 'Bl_Leukoc', 'bl_leukoc']

### bl_leukocnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['B-Leukocytes within normal value', 'b-leukocytes within normal value', 'Bl_LeukocNorm', 'bl_leukocnorm']

### bl_mma

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-MMA', 's-mma', 'Bl_MMA', 'bl_mma']

### bl_mmanorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-MMA within normal value', 's-mma within normal value', 'Bl_MMANorm', 'bl_mmanorm']

### bl_na

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Na', 's-na', 'Bl_Na', 'bl_na']

### bl_nanorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Na within normal value', 's-na within normal value', 'Bl_NaNorm', 'bl_nanorm']

### bl_probnp

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-proBNP', 's-probnp', 'Bl_proBNP', 'bl_probnp']

### bl_probnpnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-proBNP within normal value', 's-probnp within normal value', 'Bl_proBNPNorm', 'bl_probnpnorm']

### bl_sr

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['B-SR mm/hour', 'b-sr mm/hour', 'Bl_SR', 'bl_sr']

### bl_srnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['B-SR mm/hour within normal value', 'b-sr mm/hour within normal value', 'Bl_SRNorm', 'bl_srnorm']

### bl_totalca

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Ca, total', 's-ca, total', 'Bl_TotalCa', 'bl_totalca']

### bl_totalcanorm

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Ca, total within normal value', 's-ca, total within normal value', 'Bl_TotalCaNorm', 'bl_totalcanorm']

### bl_totchol

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Cholesterol, total', 's-cholesterol, total', 'Bl_TotChol', 'bl_totchol']

### bl_totcholnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Cholesterol, total within normal value', 's-cholesterol, total within normal value', 'Bl_TotCholNorm', 'bl_totcholnorm']

### bl_triglys

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Triglycerides', 's-triglycerides', 'Bl_Triglys', 'bl_triglys']

### bl_triglysnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Triglycerides within normal value', 's-triglycerides within normal value', 'Bl_TriglysNorm', 'bl_triglysnorm']

### bl_tsh

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-TSH', 's-tsh', 'Bl_TSH', 'bl_tsh']

### bl_tshnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-TSH within normal value', 's-tsh within normal value', 'Bl_TSHNorm', 'bl_tshnorm']

### bl_vitb12

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Vitamin B12 (pmol/L)', 's-vitamin b12 (pmol/l)', 'Bl_VitB12', 'bl_vitb12']

### bl_vitb12norm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Vitamin B12 (pmol/L) within normal value', 's-vitamin b12 (pmol/l) within normal value', 'Bl_VitB12Norm', 'bl_vitb12norm']

### bl_vitd

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Vitamin D 25-OH-D', 's-vitamin d 25-oh-d', 'Bl_VitD', 'bl_vitd']

### bl_vitd1_25

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Vitamin D 1,25-OH2-D', 's-vitamin d 1,25-oh2-d', 'Bl_VitD1_25', 'bl_vitd1_25']

### bl_vitd1_25norm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Vitamin D 1,25-OH2-D within normal value', 's-vitamin d 1,25-oh2-d within normal value', 'Bl_VitD1_25Norm', 'bl_vitd1_25norm']

### bl_vitdnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['S-Vitamin D 25-OH-D within normal value', 's-vitamin d 25-oh-d within normal value', 'Bl_VitDNorm', 'bl_vitdnorm']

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

### plgf_plasma_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['PlGF_plasma_CV', 'plgf_plasma_cv', 'PlGF plasma CV', 'plgf plasma cv', 'PlGF_plasma_cv']

### plgf_plasma_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['PlGF_plasma_date', 'plgf_plasma_date', 'PlGF plasma date', 'plgf plasma date']

### plgf_plasma_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['PlGF_plasma_mean', 'plgf_plasma_mean', 'PlGF plasma mean', 'plgf plasma mean']

### plgf_plasma_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['PlGF_plasma_plate', 'plgf_plasma_plate', 'PlGF plasma plate', 'plgf plasma plate']

### simoa_20_x_plasma_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['simoa_20_x_plasma_CV', 'simoa_20_x_plasma_cv', 'simoa 20 x plasma CV', 'simoa 20 x plasma cv']

### simoa_20_x_plasma_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['simoa_20_x_plasma_date', 'simoa 20 x plasma date', 'Simoa 20 X Plasma Date', 'SIMOA_20_X_PLASMA_DATE']

### simoa_20_x_plasma_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['simoa_20_x_plasma_mean', 'simoa 20 x plasma mean', 'Simoa 20 X Plasma Mean', 'SIMOA_20_X_PLASMA_MEAN']

### simoa_20_x_plasma_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['simoa_20_x_plasma_plate', 'simoa 20 x plasma plate', 'Simoa 20 X Plasma Plate', 'SIMOA_20_X_PLASMA_PLATE']

### simoa_nfl_plasma_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['simoa_nfl_plasma_CV', 'simoa_nfl_plasma_cv', 'simoa nfl plasma CV', 'simoa nfl plasma cv']

### simoa_nfl_plasma_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['simoa_nfl_plasma_date', 'simoa nfl plasma date', 'Simoa Nfl Plasma Date', 'SIMOA_NFL_PLASMA_DATE']

### simoa_nfl_plasma_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['simoa_nfl_plasma_mean', 'simoa nfl plasma mean', 'Simoa Nfl Plasma Mean', 'SIMOA_NFL_PLASMA_MEAN']

### simoa_nfl_plasma_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['simoa_nfl_plasma_plate', 'simoa nfl plasma plate', 'Simoa Nfl Plasma Plate', 'SIMOA_NFL_PLASMA_PLATE']

### simoa_ptau181_plasma_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['simoa_pTau181_plasma_CV', 'simoa_ptau181_plasma_cv', 'simoa pTau181 plasma CV', 'simoa ptau181 plasma cv', 'simoa_pTau181_plasma_cv']

### simoa_ptau181_plasma_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['simoa_pTau181_plasma_date', 'simoa_ptau181_plasma_date', 'simoa pTau181 plasma date', 'simoa ptau181 plasma date']

### simoa_ptau181_plasma_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['simoa_pTau181_plasma_mean', 'simoa_ptau181_plasma_mean', 'simoa pTau181 plasma mean', 'simoa ptau181 plasma mean']

### simoa_ptau181_plasma_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['simoa_pTau181_plasma_plate', 'simoa_ptau181_plasma_plate', 'simoa pTau181 plasma plate', 'simoa ptau181 plasma plate']

### simoa_x_34_plasma_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['simoa_x_34_plasma_CV', 'simoa_x_34_plasma_cv', 'simoa x 34 plasma CV', 'simoa x 34 plasma cv']

### simoa_x_34_plasma_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['simoa_x_34_plasma_date', 'simoa x 34 plasma date', 'Simoa X 34 Plasma Date', 'SIMOA_X_34_PLASMA_DATE']

### simoa_x_34_plasma_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['simoa_x_34_plasma_mean', 'simoa x 34 plasma mean', 'Simoa X 34 Plasma Mean', 'SIMOA_X_34_PLASMA_MEAN']

### simoa_x_34_plasma_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['simoa_x_34_plasma_plate', 'simoa x 34 plasma plate', 'Simoa X 34 Plasma Plate', 'SIMOA_X_34_PLASMA_PLATE']

### simoa_x_40_plasma_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['simoa_x_40_plasma_CV', 'simoa_x_40_plasma_cv', 'simoa x 40 plasma CV', 'simoa x 40 plasma cv']

### simoa_x_40_plasma_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['simoa_x_40_plasma_date', 'simoa x 40 plasma date', 'Simoa X 40 Plasma Date', 'SIMOA_X_40_PLASMA_DATE']

### simoa_x_40_plasma_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['simoa_x_40_plasma_mean', 'simoa x 40 plasma mean', 'Simoa X 40 Plasma Mean', 'SIMOA_X_40_PLASMA_MEAN']

### simoa_x_40_plasma_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['simoa_x_40_plasma_plate', 'simoa x 40 plasma plate', 'Simoa X 40 Plasma Plate', 'SIMOA_X_40_PLASMA_PLATE']

### ugot_bd_tau_carboxylated_plasma_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['UGOT_BD_Tau_carboxylated_plasma_mean', 'ugot_bd_tau_carboxylated_plasma_mean', 'UGOT BD Tau carboxylated plasma mean', 'ugot bd tau carboxylated plasma mean']

### ugot_bd_tau_dyed_plasma_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['UGOT_BD_Tau_dyed_plasma_mean', 'ugot_bd_tau_dyed_plasma_mean', 'UGOT BD Tau dyed plasma mean', 'ugot bd tau dyed plasma mean']

### ugot_gfap_plasma_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['UGOT_GFAP_plasma_mean', 'ugot_gfap_plasma_mean', 'UGOT GFAP plasma mean', 'ugot gfap plasma mean']

### ugot_nfl_plasma_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['UGOT_NfL_plasma_mean', 'ugot_nfl_plasma_mean', 'UGOT NfL plasma mean', 'ugot nfl plasma mean']

### ugot_p181_carboxylated_plasma_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['UGOT_p181_carboxylated_plasma_mean', 'ugot_p181_carboxylated_plasma_mean', 'UGOT p181 carboxylated plasma mean', 'ugot p181 carboxylated plasma mean']

### ugot_p181_dyed_plasma_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['UGOT_p181_dyed_plasma_mean', 'ugot_p181_dyed_plasma_mean', 'UGOT p181 dyed plasma mean', 'ugot p181 dyed plasma mean']

### ugot_p217_plasma_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['UGOT_p217_plasma_mean', 'ugot_p217_plasma_mean', 'UGOT p217 plasma mean', 'ugot p217 plasma mean']

### ugot_p231_carboxylated_plasma_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['UGOT_p231_carboxylated_plasma_mean', 'ugot_p231_carboxylated_plasma_mean', 'UGOT p231 carboxylated plasma mean', 'ugot p231 carboxylated plasma mean']

### vegf_a_plasma_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['VEGF_A_plasma_CV', 'vegf_a_plasma_cv', 'VEGF A plasma CV', 'vegf a plasma cv', 'VEGF_A_plasma_cv']

### vegf_a_plasma_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['VEGF_A_plasma_date', 'vegf_a_plasma_date', 'VEGF A plasma date', 'vegf a plasma date']

### vegf_a_plasma_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['VEGF_A_plasma_mean', 'vegf_a_plasma_mean', 'VEGF A plasma mean', 'vegf a plasma mean']

### vegf_a_plasma_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['VEGF_A_plasma_plate', 'vegf_a_plasma_plate', 'VEGF A plasma plate', 'vegf a plasma plate']

### vegf_c_plasma_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['VEGF_C_plasma_CV', 'vegf_c_plasma_cv', 'VEGF C plasma CV', 'vegf c plasma cv', 'VEGF_C_plasma_cv']

### vegf_c_plasma_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['VEGF_C_plasma_date', 'vegf_c_plasma_date', 'VEGF C plasma date', 'vegf c plasma date']

### vegf_c_plasma_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['VEGF_C_plasma_mean', 'vegf_c_plasma_mean', 'VEGF C plasma mean', 'vegf c plasma mean']

### vegf_c_plasma_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['VEGF_C_plasma_plate', 'vegf_c_plasma_plate', 'VEGF C plasma plate', 'vegf c plasma plate']
