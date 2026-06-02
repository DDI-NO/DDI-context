# Domain: bioch

## Variables

### age

- type: numeric
- level: visit
- definition: Participant age at the time of the biochemistry assessment.
- logic: CAST(COALESCE(FLOOR(CAST((CAST(((@Field1) - (@Field2))AS FLOAT4)/365) AS
         numeric)),FLOOR((EXTRACT(YEAR FROM @Field1)) - (@Field3))) AS numeric)
- synonyms: ['Age', 'age', 'AGE', 'participant age', 'subject age', 'age at biochemistry assessment']

### bl_alat

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-ALAT.
- synonyms: ['S-ALAT', 's-alat', 'Bl_ALAT', 'bl_alat', 'alanine aminotransferase', 'ALT', 'serum ALAT']

### bl_alatnorm

- type: numeric
- level: visit
- definition: Indicator of whether S-ALAT was within the normal reference range.
- synonyms: ['S-ALAT within normal value', 's-alat within normal value', 'Bl_ALATNorm', 'bl_alatnorm', 'ALAT within normal range', 'ALAT normal range', 'ALAT reference range']

### bl_albcorrca

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-Ca, albumin corrected.
- synonyms: ['S-Ca, albumin corrected', 's-ca, albumin corrected', 'Bl_AlbcorrCa', 'bl_albcorrca', 'albumin corrected calcium', 'corrected calcium', 'corrected serum calcium']

### bl_albcorrcanorm

- type: numeric
- level: visit
- definition: Indicator of whether S-Ca, albumin corrected was within the normal reference range.
- synonyms: ['S-Ca, albumin corrected within normal value', 's-ca, albumin corrected within normal value', 'Bl_AlbcorrCaNorm', 'bl_albcorrcanorm', 'albumin corrected calcium within normal range', 'albumin corrected calcium normal range', 'albumin corrected calcium reference range']

### bl_albumin

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-Albumin.
- synonyms: ['S-Albumin', 's-albumin', 'Bl_Albumin', 'bl_albumin', 'albumin', 'serum albumin', 'blood albumin']

### bl_albuminnorm

- type: numeric
- level: visit
- definition: Indicator of whether S-Albumin was within the normal reference range.
- synonyms: ['S-Albumin within normal value', 's-albumin within normal value', 'Bl_AlbuminNorm', 'bl_albuminnorm', 'albumin within normal range', 'albumin normal range', 'albumin reference range']

### bl_alp

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-ALP.
- synonyms: ['S-ALP', 's-alp', 'Bl_ALP', 'bl_alp', 'alkaline phosphatase', 'ALP', 'serum ALP']

### bl_alpnorm

- type: numeric
- level: visit
- definition: Indicator of whether S-ALP was within the normal reference range.
- synonyms: ['S-ALP within normal value', 's-alp within normal value', 'Bl_ALPNorm', 'bl_alpnorm', 'ALP within normal range', 'ALP normal range', 'ALP reference range']

### bl_apoe

- type: text
- level: visit
- definition: Measured biochemistry value for APOE genotype.
- synonyms: ['B-ApoE-genotype', 'b-apoe-genotype', 'Bl_ApoE', 'bl_apoe', 'APOE', 'apolipoprotein E genotype', 'ApoE genotype']

### bl_cdt

- type: numeric
- level: visit
- definition: Measured biochemistry value for CDT.
- synonyms: ['CDT', 'cdt', 'Bl_CDT', 'bl_cdt', 'carbohydrate-deficient transferrin', 'transferrin glycoform']

### bl_cdtnorm

- type: numeric
- level: visit
- definition: Indicator of whether CDT was within the normal reference range.
- synonyms: ['CDT within normal value', 'cdt within normal value', 'Bl_CDTNorm', 'bl_cdtnorm', 'CDT within normal range', 'CDT normal range', 'CDT reference range']

### bl_crp

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-CRP (mg/L).
- synonyms: ['S-CRP (mg/L)', 's-crp (mg/l)', 'Bl_CRP', 'bl_crp', 'C-reactive protein', 'CRP', 'serum CRP']

### bl_crpnorm

- type: numeric
- level: visit
- definition: Indicator of whether S-CRP (mg/L) was within the normal reference range.
- synonyms: ['S-CRP (mg/L) within normal value', 's-crp (mg/l) within normal value', 'Bl_CRPNorm', 'bl_crpnorm', 'C-reactive protein within normal range', 'C-reactive protein normal range', 'C-reactive protein reference range']

### bl_diffnorm

- type: numeric
- level: visit
- definition: Indicator of whether B-Diff.count was within the normal reference range.
- synonyms: ['B-Diff.count within normal value', 'b-diff.count within normal value', 'Bl_DiffNorm', 'bl_diffnorm', 'differential count within normal range', 'differential count normal range', 'differential count reference range']

### bl_ferritin

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-Ferritin.
- synonyms: ['S-Ferritin', 's-ferritin', 'Bl_Ferritin', 'bl_ferritin', 'ferritin', 'serum ferritin', 'iron stores']

### bl_ferritinnorm

- type: numeric
- level: visit
- definition: Indicator of whether S-Ferritin was within the normal reference range.
- synonyms: ['S-Ferritin within normal value', 's-ferritin within normal value', 'Bl_FerritinNorm', 'bl_ferritinnorm', 'ferritin within normal range', 'ferritin normal range', 'ferritin reference range']

### bl_folat

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-Folat nmol/L.
- synonyms: ['S-Folat nmol/L', 's-folat nmol/l', 'Bl_Folat', 'bl_folat', 'folate', 'serum folate', 'folic acid']

### bl_folatnorm

- type: numeric
- level: visit
- definition: Indicator of whether S-Folat nmol/L was within the normal reference range.
- synonyms: ['S-Folat nmol/L within normal value', 's-folat nmol/l within normal value', 'Bl_FolatNorm', 'bl_folatnorm', 'folate within normal range', 'folate normal range', 'folate reference range']

### bl_ft4

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-f T4.
- synonyms: ['S-fT4', 's-ft4', 'Bl_fT4', 'bl_ft4', 'free T4', 'thyroxine free T4', 'fT4']

### bl_ft4norm

- type: numeric
- level: visit
- definition: Indicator of whether S-f T4 was within the normal reference range.
- synonyms: ['S-fT4 within normal value', 's-ft4 within normal value', 'Bl_fT4Norm', 'bl_ft4norm', 'free T4 within normal range', 'free T4 normal range', 'free T4 reference range']

### bl_gfr

- type: numeric
- level: visit
- definition: Measured biochemistry value for GFR.
- synonyms: ['GFR', 'gfr', 'Bl_GFR', 'bl_gfr', 'glomerular filtration rate', 'estimated GFR', 'eGFR']

### bl_gfrnorm

- type: numeric
- level: visit
- definition: Indicator of whether GFR was within the normal reference range.
- synonyms: ['GFR within normal value', 'gfr within normal value', 'Bl_GFRNorm', 'bl_gfrnorm', 'GFR within normal range', 'GFR normal range', 'GFR reference range']

### bl_glu

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-Glucose mmol/L.
- synonyms: ['S-Glucose mmol/L', 's-glucose mmol/l', 'Bl_Glu', 'bl_glu', 'glucose', 'serum glucose', 'blood glucose']

### bl_glunorm

- type: numeric
- level: visit
- definition: Indicator of whether S-Glucose mmol/L was within the normal reference range.
- synonyms: ['S-Glucose mmol/L within normal value', 's-glucose mmol/l within normal value', 'Bl_GluNorm', 'bl_glunorm', 'glucose within normal range', 'glucose normal range', 'glucose reference range']

### bl_hb

- type: numeric
- level: visit
- definition: Measured biochemistry value for B-Hemoglobin g/dL.
- synonyms: ['B-Hemoglobin g/dL', 'b-hemoglobin g/dl', 'Bl_Hb', 'bl_hb', 'hemoglobin', 'blood hemoglobin', 'Hb']

### bl_hba1c

- type: numeric
- level: visit
- definition: Measured biochemistry value for B-Hb A1 C percentage.
- synonyms: ['B-HbA1C percentage', 'b-hba1c percentage', 'Bl_HbA1c', 'bl_hba1c', 'HbA1c', 'glycated hemoglobin', 'hemoglobin A1c']

### bl_hba1cnorm

- type: numeric
- level: visit
- definition: Indicator of whether B-Hb A1 C was within the normal reference range.
- synonyms: ['B-HbA1C within normal value', 'b-hba1c within normal value', 'Bl_HbA1cNorm', 'bl_hba1cnorm', 'HbA1c within normal range', 'HbA1c normal range', 'HbA1c reference range']

### bl_hbnorm

- type: numeric
- level: visit
- definition: Indicator of whether B-Hemoglobin was within the normal reference range.
- synonyms: ['B-Hemoglobin within normal value', 'b-hemoglobin within normal value', 'Bl_HbNorm', 'bl_hbnorm', 'hemoglobin within normal range', 'hemoglobin normal range', 'hemoglobin reference range']

### bl_hct

- type: numeric
- level: visit
- definition: Measured biochemistry value for B-Hematocrit.
- synonyms: ['B-Hematocrit', 'b-hematocrit', 'Bl_Hct', 'bl_hct', 'hematocrit', 'blood hematocrit', 'packed cell volume']

### bl_hctnorm

- type: numeric
- level: visit
- definition: Indicator of whether B-Hematocrit was within the normal reference range.
- synonyms: ['B-Hematocrit within normal value', 'b-hematocrit within normal value', 'Bl_HctNorm', 'bl_hctnorm', 'hematocrit within normal range', 'hematocrit normal range', 'hematocrit reference range']

### bl_hdl

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-HDL.
- synonyms: ['S-HDL', 's-hdl', 'Bl_HDL', 'bl_hdl', 'HDL cholesterol', 'high-density lipoprotein', 'HDL']

### bl_hdlnorm

- type: numeric
- level: visit
- definition: Indicator of whether S-HDL was within the normal reference range.
- synonyms: ['S-HDL within normal value', 's-hdl within normal value', 'Bl_HDLNorm', 'bl_hdlnorm', 'HDL cholesterol within normal range', 'HDL cholesterol normal range', 'HDL cholesterol reference range']

### bl_homocyst

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-Homocystein.
- synonyms: ['S-Homocystein', 's-homocystein', 'Bl_Homocyst', 'bl_homocyst', 'homocysteine', 'serum homocysteine', 'homocystein']

### bl_homocystnorm

- type: numeric
- level: visit
- definition: Indicator of whether S-Homocystein was within the normal reference range.
- synonyms: ['S-Homocystein within normal value', 's-homocystein within normal value', 'Bl_HomocystNorm', 'bl_homocystnorm', 'homocysteine within normal range', 'homocysteine normal range', 'homocysteine reference range']

### bl_k

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-K.
- synonyms: ['S-K', 's-k', 'Bl_K', 'bl_k', 'potassium', 'serum potassium', 'K']

### bl_knorm

- type: numeric
- level: visit
- definition: Indicator of whether S-K was within the normal reference range.
- synonyms: ['S-K within normal value', 's-k within normal value', 'Bl_KNorm', 'bl_knorm', 'potassium within normal range', 'potassium normal range', 'potassium reference range']

### bl_kreatinin

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-Kreatinin.
- synonyms: ['S-Kreatinin', 's-kreatinin', 'Bl_Kreatinin', 'bl_kreatinin', 'creatinine', 'serum creatinine', 'kreatinin']

### bl_kreatininnorm

- type: numeric
- level: visit
- definition: Indicator of whether S-Kreatinin was within the normal reference range.
- synonyms: ['S-Kreatinin within normal value', 's-kreatinin within normal value', 'Bl_KreatininNorm', 'bl_kreatininnorm', 'creatinine within normal range', 'creatinine normal range', 'creatinine reference range']

### bl_ldl

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-LDL.
- synonyms: ['S-LDL', 's-ldl', 'Bl_LDL', 'bl_ldl', 'LDL cholesterol', 'low-density lipoprotein', 'LDL']

### bl_ldlnorm

- type: numeric
- level: visit
- definition: Indicator of whether S-LDL was within the normal reference range.
- synonyms: ['S-LDL within normal value', 's-ldl within normal value', 'Bl_LDLNorm', 'bl_ldlnorm', 'LDL cholesterol within normal range', 'LDL cholesterol normal range', 'LDL cholesterol reference range']

### bl_leukoc

- type: numeric
- level: visit
- definition: Measured biochemistry value for B-Leukocytes.
- synonyms: ['B-Leukocytes', 'b-leukocytes', 'Bl_Leukoc', 'bl_leukoc', 'leukocytes', 'white blood cell count', 'WBC']

### bl_leukocnorm

- type: numeric
- level: visit
- definition: Indicator of whether B-Leukocytes was within the normal reference range.
- synonyms: ['B-Leukocytes within normal value', 'b-leukocytes within normal value', 'Bl_LeukocNorm', 'bl_leukocnorm', 'leukocytes within normal range', 'leukocytes normal range', 'leukocytes reference range']

### bl_mma

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-MMA.
- synonyms: ['S-MMA', 's-mma', 'Bl_MMA', 'bl_mma', 'methylmalonic acid', 'MMA', 'serum MMA']

### bl_mmanorm

- type: numeric
- level: visit
- definition: Indicator of whether S-MMA was within the normal reference range.
- synonyms: ['S-MMA within normal value', 's-mma within normal value', 'Bl_MMANorm', 'bl_mmanorm', 'methylmalonic acid within normal range', 'methylmalonic acid normal range', 'methylmalonic acid reference range']

### bl_na

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-Na.
- synonyms: ['S-Na', 's-na', 'Bl_Na', 'bl_na', 'sodium', 'serum sodium', 'Na']

### bl_nanorm

- type: numeric
- level: visit
- definition: Indicator of whether S-Na was within the normal reference range.
- synonyms: ['S-Na within normal value', 's-na within normal value', 'Bl_NaNorm', 'bl_nanorm', 'sodium within normal range', 'sodium normal range', 'sodium reference range']

### bl_probnp

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-pro BNP.
- synonyms: ['S-proBNP', 's-probnp', 'Bl_proBNP', 'bl_probnp', 'proBNP', 'pro-BNP', 'serum proBNP']

### bl_probnpnorm

- type: numeric
- level: visit
- definition: Indicator of whether S-pro BNP was within the normal reference range.
- synonyms: ['S-proBNP within normal value', 's-probnp within normal value', 'Bl_proBNPNorm', 'bl_probnpnorm', 'proBNP within normal range', 'proBNP normal range', 'proBNP reference range']

### bl_sr

- type: numeric
- level: visit
- definition: Measured biochemistry value for B-SR mm/hour.
- synonyms: ['B-SR mm/hour', 'b-sr mm/hour', 'Bl_SR', 'bl_sr', 'sedimentation rate', 'erythrocyte sedimentation rate', 'ESR']

### bl_srnorm

- type: numeric
- level: visit
- definition: Indicator of whether B-SR mm/hour was within the normal reference range.
- synonyms: ['B-SR mm/hour within normal value', 'b-sr mm/hour within normal value', 'Bl_SRNorm', 'bl_srnorm', 'sedimentation rate within normal range', 'sedimentation rate normal range', 'sedimentation rate reference range']

### bl_totalca

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-Ca, total.
- synonyms: ['S-Ca, total', 's-ca, total', 'Bl_TotalCa', 'bl_totalca', 'total calcium', 'serum calcium', 'calcium total']

### bl_totalcanorm

- type: numeric
- level: visit
- definition: Indicator of whether S-Ca, total was within the normal reference range.
- synonyms: ['S-Ca, total within normal value', 's-ca, total within normal value', 'Bl_TotalCaNorm', 'bl_totalcanorm', 'total calcium within normal range', 'total calcium normal range', 'total calcium reference range']

### bl_totchol

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-Cholesterol, total.
- synonyms: ['S-Cholesterol, total', 's-cholesterol, total', 'Bl_TotChol', 'bl_totchol', 'total cholesterol', 'serum cholesterol', 'cholesterol total']

### bl_totcholnorm

- type: numeric
- level: visit
- definition: Indicator of whether S-Cholesterol, total was within the normal reference range.
- synonyms: ['S-Cholesterol, total within normal value', 's-cholesterol, total within normal value', 'Bl_TotCholNorm', 'bl_totcholnorm', 'total cholesterol within normal range', 'total cholesterol normal range', 'total cholesterol reference range']

### bl_triglys

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-Triglycerides.
- synonyms: ['S-Triglycerides', 's-triglycerides', 'Bl_Triglys', 'bl_triglys', 'triglycerides', 'serum triglycerides', 'triglyceride level']

### bl_triglysnorm

- type: numeric
- level: visit
- definition: Indicator of whether S-Triglycerides was within the normal reference range.
- synonyms: ['S-Triglycerides within normal value', 's-triglycerides within normal value', 'Bl_TriglysNorm', 'bl_triglysnorm', 'triglycerides within normal range', 'triglycerides normal range', 'triglycerides reference range']

### bl_tsh

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-TSH.
- synonyms: ['S-TSH', 's-tsh', 'Bl_TSH', 'bl_tsh', 'thyroid-stimulating hormone', 'thyrotropin', 'TSH']

### bl_tshnorm

- type: numeric
- level: visit
- definition: Indicator of whether S-TSH was within the normal reference range.
- synonyms: ['S-TSH within normal value', 's-tsh within normal value', 'Bl_TSHNorm', 'bl_tshnorm', 'TSH within normal range', 'TSH normal range', 'TSH reference range']

### bl_vitb12

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-Vitamin B12 (pmol/L).
- synonyms: ['S-Vitamin B12 (pmol/L)', 's-vitamin b12 (pmol/l)', 'Bl_VitB12', 'bl_vitb12', 'vitamin B12', 'serum vitamin B12', 'cobalamin']

### bl_vitb12norm

- type: numeric
- level: visit
- definition: Indicator of whether S-Vitamin B12 (pmol/L) was within the normal reference range.
- synonyms: ['S-Vitamin B12 (pmol/L) within normal value', 's-vitamin b12 (pmol/l) within normal value', 'Bl_VitB12Norm', 'bl_vitb12norm', 'vitamin B12 within normal range', 'vitamin B12 normal range', 'vitamin B12 reference range']

### bl_vitd

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-Vitamin D 25-OH-D.
- synonyms: ['S-Vitamin D 25-OH-D', 's-vitamin d 25-oh-d', 'Bl_VitD', 'bl_vitd', '25-hydroxyvitamin D', 'vitamin D 25-OH', 'serum vitamin D']

### bl_vitd1_25

- type: numeric
- level: visit
- definition: Measured biochemistry value for S-Vitamin D 1,25-OH2-D.
- synonyms: ['S-Vitamin D 1,25-OH2-D', 's-vitamin d 1,25-oh2-d', 'Bl_VitD1_25', 'bl_vitd1_25', '1,25-dihydroxyvitamin D', 'calcitriol', 'vitamin D 1,25-OH2']

### bl_vitd1_25norm

- type: numeric
- level: visit
- definition: Indicator of whether S-Vitamin D 1,25-OH2-D was within the normal reference range.
- synonyms: ['S-Vitamin D 1,25-OH2-D within normal value', 's-vitamin d 1,25-oh2-d within normal value', 'Bl_VitD1_25Norm', 'bl_vitd1_25norm', '1,25-dihydroxyvitamin D within normal range', '1,25-dihydroxyvitamin D normal range', '1,25-dihydroxyvitamin D reference range']

### bl_vitdnorm

- type: numeric
- level: visit
- definition: Indicator of whether S-Vitamin D 25-OH-D was within the normal reference range.
- synonyms: ['S-Vitamin D 25-OH-D within normal value', 's-vitamin d 25-oh-d within normal value', 'Bl_VitDNorm', 'bl_vitdnorm', '25-hydroxyvitamin D within normal range', '25-hydroxyvitamin D normal range', '25-hydroxyvitamin D reference range']

### date

- type: date
- level: visit
- definition: Date when the biochemistry assessment was performed.
- synonyms: ['Date', 'date', 'DATE', 'biochemistry date', 'blood biochemistry date', 'assessment date']

### label

- type: text
- level: visit
- definition: Label identifying the biochemistry record.
- logic: COALESCE(@Field2, @Field1)
- synonyms: ['Label', 'label', 'LABEL', 'record label', 'biochemistry label', 'biochemistry record label']

### plgf_plasma_cv

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma Pl GF CV.
- synonyms: ['PlGF_plasma_CV', 'plgf_plasma_cv', 'PlGF plasma CV', 'plgf plasma cv', 'PlGF_plasma_cv', 'PlGF plasma coefficient of variation', 'placental growth factor plasma CV', 'placental growth factor plasma assay CV']

### plgf_plasma_date

- type: date
- level: visit
- definition: Date when the Plasma PlGF measurement was obtained.
- synonyms: ['PlGF_plasma_date', 'plgf_plasma_date', 'PlGF plasma date', 'plgf plasma date', 'PlGF plasma analysis date', 'placental growth factor plasma date analyzed', 'placental growth factor plasma assay date']

### plgf_plasma_mean

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma Pl GF mean.
- synonyms: ['PlGF_plasma_mean', 'plgf_plasma_mean', 'PlGF plasma mean', 'plgf plasma mean', 'placental growth factor plasma concentration', 'placental growth factor plasma average']

### plgf_plasma_plate

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma Pl GF plate.
- synonyms: ['PlGF_plasma_plate', 'plgf_plasma_plate', 'PlGF plasma plate', 'plgf plasma plate', 'PlGF plasma assay plate', 'placental growth factor plasma plate number', 'placental growth factor plasma plate']

### simoa_20_x_plasma_cv

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma x20 CV (SIMOA).
- synonyms: ['simoa_20_x_plasma_CV', 'simoa_20_x_plasma_cv', 'simoa 20 x plasma CV', 'simoa 20 x plasma cv', 'SIMOA x20 plasma coefficient of variation', 'x20 plasma CV', 'x20 plasma assay CV']

### simoa_20_x_plasma_date

- type: date
- level: visit
- definition: Date when the Plasma x20 (SIMOA) measurement was obtained.
- synonyms: ['simoa_20_x_plasma_date', 'simoa 20 x plasma date', 'Simoa 20 X Plasma Date', 'SIMOA_20_X_PLASMA_DATE', 'SIMOA x20 plasma analysis date', 'x20 plasma date analyzed', 'x20 plasma assay date']

### simoa_20_x_plasma_mean

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma x20 mean (SIMOA).
- synonyms: ['simoa_20_x_plasma_mean', 'simoa 20 x plasma mean', 'Simoa 20 X Plasma Mean', 'SIMOA_20_X_PLASMA_MEAN', 'SIMOA x20 plasma mean', 'x20 plasma concentration', 'x20 plasma average']

### simoa_20_x_plasma_plate

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma x20 plate (SIMOA).
- synonyms: ['simoa_20_x_plasma_plate', 'simoa 20 x plasma plate', 'Simoa 20 X Plasma Plate', 'SIMOA_20_X_PLASMA_PLATE', 'SIMOA x20 plasma assay plate', 'x20 plasma plate number', 'x20 plasma plate']

### simoa_nfl_plasma_cv

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma Nf L CV (SIMOA).
- synonyms: ['simoa_nfl_plasma_CV', 'simoa_nfl_plasma_cv', 'simoa nfl plasma CV', 'simoa nfl plasma cv', 'SIMOA NfL plasma coefficient of variation', 'NfL plasma CV', 'NfL plasma assay CV']

### simoa_nfl_plasma_date

- type: date
- level: visit
- definition: Date when the Plasma NfL (SIMOA) measurement was obtained.
- synonyms: ['simoa_nfl_plasma_date', 'simoa nfl plasma date', 'Simoa Nfl Plasma Date', 'SIMOA_NFL_PLASMA_DATE', 'SIMOA NfL plasma analysis date', 'NfL plasma date analyzed', 'NfL plasma assay date']

### simoa_nfl_plasma_mean

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma Nf L mean (SIMOA).
- synonyms: ['simoa_nfl_plasma_mean', 'simoa nfl plasma mean', 'Simoa Nfl Plasma Mean', 'SIMOA_NFL_PLASMA_MEAN', 'NfL plasma concentration', 'NfL plasma average']

### simoa_nfl_plasma_plate

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma Nf L plate (SIMOA).
- synonyms: ['simoa_nfl_plasma_plate', 'simoa nfl plasma plate', 'Simoa Nfl Plasma Plate', 'SIMOA_NFL_PLASMA_PLATE', 'SIMOA NfL plasma assay plate', 'NfL plasma plate number', 'NfL plasma plate']

### simoa_ptau181_plasma_cv

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma p Tau181 CV (SIMOA).
- synonyms: ['simoa_pTau181_plasma_CV', 'simoa_ptau181_plasma_cv', 'simoa pTau181 plasma CV', 'simoa ptau181 plasma cv', 'simoa_pTau181_plasma_cv', 'SIMOA pTau181 plasma coefficient of variation', 'pTau181 plasma CV', 'pTau181 plasma assay CV']

### simoa_ptau181_plasma_date

- type: date
- level: visit
- definition: Date when the Plasma pTau181 (SIMOA) measurement was obtained.
- synonyms: ['simoa_pTau181_plasma_date', 'simoa_ptau181_plasma_date', 'simoa pTau181 plasma date', 'simoa ptau181 plasma date', 'SIMOA pTau181 plasma analysis date', 'pTau181 plasma date analyzed', 'pTau181 plasma assay date']

### simoa_ptau181_plasma_mean

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma p Tau181 mean (SIMOA).
- synonyms: ['simoa_pTau181_plasma_mean', 'simoa_ptau181_plasma_mean', 'simoa pTau181 plasma mean', 'simoa ptau181 plasma mean', 'pTau181 plasma concentration', 'pTau181 plasma average']

### simoa_ptau181_plasma_plate

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma p Tau181 plate (SIMOA).
- synonyms: ['simoa_pTau181_plasma_plate', 'simoa_ptau181_plasma_plate', 'simoa pTau181 plasma plate', 'simoa ptau181 plasma plate', 'SIMOA pTau181 plasma assay plate', 'pTau181 plasma plate number', 'pTau181 plasma plate']

### simoa_x_34_plasma_cv

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma x34 CV (SIMOA).
- synonyms: ['simoa_x_34_plasma_CV', 'simoa_x_34_plasma_cv', 'simoa x 34 plasma CV', 'simoa x 34 plasma cv', 'SIMOA x34 plasma coefficient of variation', 'x34 plasma CV', 'x34 plasma assay CV']

### simoa_x_34_plasma_date

- type: date
- level: visit
- definition: Date when the Plasma x34 (SIMOA) measurement was obtained.
- synonyms: ['simoa_x_34_plasma_date', 'simoa x 34 plasma date', 'Simoa X 34 Plasma Date', 'SIMOA_X_34_PLASMA_DATE', 'SIMOA x34 plasma analysis date', 'x34 plasma date analyzed', 'x34 plasma assay date']

### simoa_x_34_plasma_mean

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma x34 mean (SIMOA).
- synonyms: ['simoa_x_34_plasma_mean', 'simoa x 34 plasma mean', 'Simoa X 34 Plasma Mean', 'SIMOA_X_34_PLASMA_MEAN', 'SIMOA x34 plasma mean', 'x34 plasma concentration', 'x34 plasma average']

### simoa_x_34_plasma_plate

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma x34 plate (SIMOA).
- synonyms: ['simoa_x_34_plasma_plate', 'simoa x 34 plasma plate', 'Simoa X 34 Plasma Plate', 'SIMOA_X_34_PLASMA_PLATE', 'SIMOA x34 plasma assay plate', 'x34 plasma plate number', 'x34 plasma plate']

### simoa_x_40_plasma_cv

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma x40 CV (SIMOA).
- synonyms: ['simoa_x_40_plasma_CV', 'simoa_x_40_plasma_cv', 'simoa x 40 plasma CV', 'simoa x 40 plasma cv', 'SIMOA x40 plasma coefficient of variation', 'x40 plasma CV', 'x40 plasma assay CV']

### simoa_x_40_plasma_date

- type: date
- level: visit
- definition: Date when the Plasma x40 (SIMOA) measurement was obtained.
- synonyms: ['simoa_x_40_plasma_date', 'simoa x 40 plasma date', 'Simoa X 40 Plasma Date', 'SIMOA_X_40_PLASMA_DATE', 'SIMOA x40 plasma analysis date', 'x40 plasma date analyzed', 'x40 plasma assay date']

### simoa_x_40_plasma_mean

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma x40 mean (SIMOA).
- synonyms: ['simoa_x_40_plasma_mean', 'simoa x 40 plasma mean', 'Simoa X 40 Plasma Mean', 'SIMOA_X_40_PLASMA_MEAN', 'SIMOA x40 plasma mean', 'x40 plasma concentration', 'x40 plasma average']

### simoa_x_40_plasma_plate

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma x40 plate (SIMOA).
- synonyms: ['simoa_x_40_plasma_plate', 'simoa x 40 plasma plate', 'Simoa X 40 Plasma Plate', 'SIMOA_X_40_PLASMA_PLATE', 'SIMOA x40 plasma assay plate', 'x40 plasma plate number', 'x40 plasma plate']

### ugot_bd_tau_carboxylated_plasma_mean

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma BDTau carboxylated mean (UGOT).
- synonyms: ['UGOT_BD_Tau_carboxylated_plasma_mean', 'ugot_bd_tau_carboxylated_plasma_mean', 'UGOT BD Tau carboxylated plasma mean', 'ugot bd tau carboxylated plasma mean', 'UGOT BD-Tau carboxylated plasma mean', 'BD-Tau carboxylated plasma concentration', 'BD-Tau carboxylated plasma average']

### ugot_bd_tau_dyed_plasma_mean

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma BDTau dyed mean (UGOT).
- synonyms: ['UGOT_BD_Tau_dyed_plasma_mean', 'ugot_bd_tau_dyed_plasma_mean', 'UGOT BD Tau dyed plasma mean', 'ugot bd tau dyed plasma mean', 'UGOT BD-Tau dyed plasma mean', 'BD-Tau dyed plasma concentration', 'BD-Tau dyed plasma average']

### ugot_gfap_plasma_mean

- type: numeric
- level: visit
- definition: Mean Plasma Growth Glial fibrillary acidic protein (GFAP) (UGOT).
- synonyms: ['UGOT_GFAP_plasma_mean', 'ugot_gfap_plasma_mean', 'UGOT GFAP plasma mean', 'ugot gfap plasma mean', 'GFAP plasma concentration', 'Growth Glial fibrillary acidic protein plasma concentration', 'GFAP plasma average', 'Growth Glial fibrillary acidic protein plasma average']

### ugot_nfl_plasma_mean

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma Nf L mean (UGOT).
- synonyms: ['UGOT_NfL_plasma_mean', 'ugot_nfl_plasma_mean', 'UGOT NfL plasma mean', 'ugot nfl plasma mean', 'NfL plasma concentration', 'NfL plasma average']

### ugot_p181_carboxylated_plasma_mean

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma p181 carboxylated mean (UGOT).
- synonyms: ['UGOT_p181_carboxylated_plasma_mean', 'ugot_p181_carboxylated_plasma_mean', 'UGOT p181 carboxylated plasma mean', 'ugot p181 carboxylated plasma mean', 'p181 carboxylated plasma concentration', 'ptau 181 carboxylated plasma concentration', 'p-tau 181 carboxylated plasma concentration', 'p181 carboxylated plasma average']

### ugot_p181_dyed_plasma_mean

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma p181 dyed mean (UGOT).
- synonyms: ['Plasma ptau 181 dyed mean (UGOT)', 'Plasma p-tau 181 dyed mean (UGOT)', 'UGOT_p181_dyed_plasma_mean', 'ugot_p181_dyed_plasma_mean', 'UGOT p181 dyed plasma mean', 'ugot p181 dyed plasma mean', 'p181 dyed plasma concentration', 'p181 dyed plasma average']

### ugot_p217_plasma_mean

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma p217 mean (UGOT).
- synonyms: ['UGOT_p217_plasma_mean', 'ugot_p217_plasma_mean', 'UGOT p217 plasma mean', 'ugot p217 plasma mean', 'p217 plasma concentration', 'p217 plasma average']

### ugot_p231_carboxylated_plasma_mean

- type: numeric
- level: visit
- definition: Plasma p-tau-231 carboxylated mean (UGOT).
- synonyms: ['UGOT_p231_carboxylated_plasma_mean', 'ugot_p231_carboxylated_plasma_mean', 'UGOT p231 carboxylated plasma mean', 'ugot p231 carboxylated plasma mean', 'p231 carboxylated plasma concentration', 'p231 carboxylated plasma average', 'Plasma p-tau 231 carboxylated mean (UGOT)']

### vegf_a_plasma_cv

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma VEGF-A CV.
- synonyms: ['VEGF_A_plasma_CV', 'vegf_a_plasma_cv', 'VEGF A plasma CV', 'vegf a plasma cv', 'VEGF_A_plasma_cv', 'VEGF-A plasma coefficient of variation', 'vascular endothelial growth factor A plasma CV', 'vascular endothelial growth factor A plasma assay CV']

### vegf_a_plasma_date

- type: date
- level: visit
- definition: Date when the Plasma VEGF-A measurement was obtained.
- synonyms: ['VEGF_A_plasma_date', 'vegf_a_plasma_date', 'VEGF A plasma date', 'vegf a plasma date', 'VEGF-A plasma analysis date', 'vascular endothelial growth factor A plasma date analyzed', 'vascular endothelial growth factor A plasma assay date']

### vegf_a_plasma_mean

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma VEGF-A mean.
- synonyms: ['VEGF_A_plasma_mean', 'vegf_a_plasma_mean', 'VEGF A plasma mean', 'vegf a plasma mean', 'VEGF-A plasma mean', 'vascular endothelial growth factor A plasma concentration', 'vascular endothelial growth factor A plasma average']

### vegf_a_plasma_plate

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma VEGF-A plate.
- synonyms: ['VEGF_A_plasma_plate', 'vegf_a_plasma_plate', 'VEGF A plasma plate', 'vegf a plasma plate', 'VEGF-A plasma assay plate', 'vascular endothelial growth factor A plasma plate number', 'vascular endothelial growth factor A plasma plate']

### vegf_c_plasma_cv

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma VEGF-C CV.
- synonyms: ['VEGF_C_plasma_CV', 'vegf_c_plasma_cv', 'VEGF C plasma CV', 'vegf c plasma cv', 'VEGF_C_plasma_cv', 'VEGF-C plasma coefficient of variation', 'vascular endothelial growth factor C plasma CV', 'vascular endothelial growth factor C plasma assay CV']

### vegf_c_plasma_date

- type: date
- level: visit
- definition: Date when the Plasma VEGF-C measurement was obtained.
- synonyms: ['VEGF_C_plasma_date', 'vegf_c_plasma_date', 'VEGF C plasma date', 'vegf c plasma date', 'VEGF-C plasma analysis date', 'vascular endothelial growth factor C plasma date analyzed', 'vascular endothelial growth factor C plasma assay date']

### vegf_c_plasma_mean

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma VEGF-C mean.
- synonyms: ['VEGF_C_plasma_mean', 'vegf_c_plasma_mean', 'VEGF C plasma mean', 'vegf c plasma mean', 'VEGF-C plasma mean', 'vascular endothelial growth factor C plasma concentration', 'vascular endothelial growth factor C plasma average']

### vegf_c_plasma_plate

- type: numeric
- level: visit
- definition: Measured biochemistry value for Plasma VEGF-C plate.
- synonyms: ['VEGF_C_plasma_plate', 'vegf_c_plasma_plate', 'VEGF C plasma plate', 'vegf c plasma plate', 'VEGF-C plasma assay plate', 'vascular endothelial growth factor C plasma plate number', 'vascular endothelial growth factor C plasma plate']
