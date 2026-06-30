# Domain: csf

## Variables

### a

- type: categorical
- level: visit
- definition: Amyloid status based on the Aβ42/Aβ40 ratio. Cutoff point of 0.0774. It is the main variable for amyloid status classification in the CSF domain.
- values:
  - 1
  - 0
- logic: case when @msd_ab_42_mean/@msd_ab_40_mean <= 0.0774 then 1 when @msd_ab_42_mean/@msd_ab_40_mean is null then null else 0 END
- synonyms: ['A_ratio', 'a_ratio', 'A ratio', 'a ratio', 'a']

### a_hierarchical

- type: categorical
- level: visit
- definition: Derived amyloid classification based on availability of different amyloid status variables and using the following hierarchy: 1) Amyloid-PET, 2) Mesoscale Aβ42/Aβ40 ratio (if available, with cutoff point of 0.0774), 3) CSF Aβ42 (if available, with subject- and date-specific cutoff).
- values:
  - @amypet_conclu
  - 1
  - 0
- logic: COALESCE(case when @amypet_conclu = 0 or @amypet_conclu = 1 then @amypet_conclu end,
				 case when @msd_ab_42_mean/@msd_ab_40_mean <= 0.0774 then 1 when @msd_ab_42_mean/@msd_ab_40_mean is null then null else 0 end,
				 (CASE WHEN @csf_abeta42 < abeta_cutoff(@subject_label, @expdate) then 1  when @csf_abeta42 is null then null else 0 end))
- synonyms: ['A_hierarchical', 'a_hierarchical', 'A hierarchical', 'a hierarchical']

### a_inno

- type: categorical
- level: visit
- definition: Amyloid status based on the Innotest Aβ42 assay. Cutoff is subject- and date-specific, calculated using the abeta_cutoff variable.
- values:
  - 1
  - 0
- logic: (CASE WHEN @csf_abeta42 < abeta_cutoff(@subject_label, @expdate) then 1  when @csf_abeta42 is null then null else 0 end)
- synonyms: ['A_innotest', 'a_innotest', 'A innotest', 'a innotest', 'a_inno']

### a_ratio

- type: categorical
- level: visit
- definition: Amyloid status based on the Aβ42/Aβ40 ratio. Cutoff point of 0.0774. This variable is specified for distinction from other amyloid status variables, but it has the same value as variable 'a'.
- values:
  - 1
  - 0
- logic: case when @msd_ab_42_mean/@msd_ab_40_mean <= 0.0774 then 1 when @msd_ab_42_mean/@msd_ab_40_mean is null then null else 0 END
- synonyms: ['A_ratio', 'a_ratio', 'Amyloid status based on Abeta ratio', 'a ratio']

### abeta_cutoff

- type: numeric
- level: visit
- definition: Subject- and date-specific Aβ42 cutoff used for CSF amyloid classification.
- logic: abeta_cutoff(@subject_label, @expdate)
- synonyms: ['Abeta cutoff', 'abeta cutoff', 'abeta_cutoff']

### age

- type: numeric
- level: visit
- definition: Participant age at the time of the CSF assessment.
- logic: CAST(COALESCE(FLOOR(CAST((CAST(((@Field1) - (@Field2))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @Field1)) - (@Field3))) AS numeric)
- synonyms: ['Age', 'age', 'AGE']

### albumin_ratio

- type: numeric
- level: visit
- definition: CSF/Plasma Albumin Ratio.
- synonyms: ['CSF/Plasma Albumin Ratio', 'csf/plasma albumin ratio', 'ALBUMIN_RATIO', 'albumin_ratio']

### alpha2m_date

- type: date
- level: visit
- definition: Date when the alpha-2-macroglobulin measurement was obtained.
- synonyms: ['alpha-2-macroglobulin date', 'alpha2M_date', 'alpha2m_date']

### alpha2m_mean

- type: numeric
- level: visit
- definition: Mean alpha-2-macroglobulin concentration in CSF.
- synonyms: ['alpha-2-macroglobulin mean', 'alpha2M mean', 'α2M', 'A2M', 'alpha2M_mean', 'alpha2m_mean']

### alpha2m_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for alpha-2-macroglobulin
- synonyms: ['alpha2M_plate', 'alpha2m_plate', 'alpha2m plate', 'Alpha2M Plate', 'ALPHA2M_PLATE']

### atn

- type: categorical
- level: visit
- definition: ATN classification based on CSF biomarkers. Amyloid status is based on Mesoscale Aβ42/Aβ40 ratio. The variable combines the three ATN components into a single classification string, with the format 'A{+/-}T{+/-}N{+/-}', where '+' indicates positive biomarker status, '-' indicates negative biomarker status, and 'u' indicates unknown biomarker status (i.e., when the relevant biomarker measurement is not available to determine positivity/negativity).
- values:
  - +
  - u
  - -
- logic: 'A' || COALESCE(case when @msd_ab_42_mean/@msd_ab_40_mean <= 0.0774 then '+' when @msd_ab_42_mean/@msd_ab_40_mean is null then null else '-' end, 'u') || 
		'T' || (CASE WHEN @expdate < '2020-10-01' and @csf_ptau >= 66.5 then '+' 
            /* New cutoff value from 2020-10-01 */
            WHEN @expdate >= '2020-10-01' and @csf_ptau >= 19 then '+' 
            WHEN  @csf_ptau is null then 'u' 
            else '-' end) ||
		'N' || CASE WHEN @expdate < '2020-10-01' and @csf_tottau >= 378 then '+'
				WHEN @expdate >= '2020-10-01' and @csf_tottau > 228 then '+'
				WHEN @csf_tottau is null then 'u' 
				else '-'
			END
- synonyms: ['ATN', 'atn', 'Atn']

### atn_amypet

- type: categorical
- level: visit
- definition: Derived ATN classification combining CSF biomarkers. Amyloid status is determined by a hierarchy of amyloid status variables, with amyloid PET status taking precedence over CSF biomarkers. The variable combines the three ATN components into a single classification string, with the format 'A{+/-}T{+/-}N{+/-}', where '+' indicates positive biomarker status, '-' indicates negative biomarker status, and 'u' indicates unknown biomarker status (i.e., when the relevant biomarker measurement is not available to determine positivity/negativity).
- values:
  - +
  - u
  - -
- logic: 'A' || COALESCE(COALESCE(case when @amypet_conclu = 0 then '+' when @amypet_conclu = 1 then '+' when @amypet_conclu is null then null end,
				 case when @msd_ab_42_mean/@msd_ab_40_mean <= 0.0774 then '+' when @msd_ab_42_mean/@msd_ab_40_mean is null then null else '-' end,
				 (CASE WHEN @csf_abeta42 < abeta_cutoff(@subject_label, @expdate) then '+'  when @csf_abeta42 is null then null else '-' end)), 'u') || 
		'T' || (CASE WHEN @expdate < '2020-10-01' and @csf_ptau >= 66.5 then '+' 
            /* New cutoff value from 2020-10-01 */
            WHEN @expdate >= '2020-10-01' and @csf_ptau >= 19 then '+' 
            WHEN  @csf_ptau is null then 'u' 
            else '-' end) ||
		'N' || CASE WHEN @expdate < '2020-10-01' and @csf_tottau >= 378 then '+'
				WHEN @expdate >= '2020-10-01' and @csf_tottau > 228 then '+'
				WHEN @csf_tottau is null then 'u' 
				else '-'
			END
- synonyms: ['ATN_amypet', 'atn_amypet', 'ATN amypet', 'atn amypet']

### atn_inno

- type: categorical
- level: visit
- definition: Derived ATN classification based on Innotest amyloid status and CSF tau biomarkers. Amyloid status is determined by Innotest Aβ42 levels, with cutoff values subject- and date-specific. The variable combines the three ATN components into a single classification string, with the format 'A{+/-}T{+/-}N{+/-}', where '+' indicates positive biomarker status, '-' indicates negative biomarker status, and 'u' indicates unknown biomarker status (i.e., when the relevant biomarker measurement is not available to determine positivity/negativity).
- values:
  - +
  - u
  - -
- logic: 'A' || COALESCE((CASE WHEN @csf_abeta42 < abeta_cutoff(@subject_label, @expdate) then '+'  when @csf_abeta42 is null then null else '-' end), 'u') || 
		'T' || (CASE WHEN @expdate < '2020-10-01' and @csf_ptau >= 66.5 then '+' 
            /* New cutoff value from 2020-10-01 */
            WHEN @expdate >= '2020-10-01' and @csf_ptau >= 19 then '+' 
            WHEN  @csf_ptau is null then 'u' 
            else '-' end) ||
		'N' || CASE WHEN @expdate < '2020-10-01' and @csf_tottau >= 378 then '+'
				WHEN @expdate >= '2020-10-01' and @csf_tottau > 228 then '+'
				WHEN @csf_tottau is null then 'u' 
				else '-'
			END
- synonyms: ['ATN Innotest', 'atn innotest', 'atn_inno']

### axl_date

- type: date
- level: visit
- definition: Date when the Axl measurement was obtained.
- synonyms: ['Axl date', 'axl date', 'axl_date']

### axl_mean

- type: numeric
- level: visit
- definition: Mean Axl concentration in CSF.
- synonyms: ['Axl mean', 'axl mean', 'axl_mean']

### axl_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for Axl
- synonyms: ['Axl plate', 'axl plate', 'axl_plate']

### bace_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for BACE concentration in CSF.
- synonyms: ['BACE CV', 'bace cv', 'BACE_cv', 'bace_cv']

### bace_date

- type: date
- level: visit
- definition: Date when the BACE measurement was obtained.
- synonyms: ['BACE date', 'bace date', 'BACE_date', 'bace_date']

### bace_mean

- type: numeric
- level: visit
- definition: Mean BACE concentration in CSF.
- synonyms: ['BACE mean', 'Beta-site APP cleaving enzyme 1 mean', 'Beta-secretase 1 mean', 'BACE1', 'bace mean', 'BACE_mean', 'bace_mean']

### bace_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for BACE
- synonyms: ['BACE plate', 'bace plate', 'BACE_plate', 'bace_plate']

### clusterin_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for Clusterin concentration in CSF.
- synonyms: ['Clusterin CV', 'clusterin cv', 'Clusterin_cv', 'clusterin_cv']

### clusterin_date

- type: date
- level: visit
- definition: Date when the Clusterin measurement was obtained.
- synonyms: ['Clusterin date', 'clusterin date', 'Clusterin_date', 'clusterin_date']

### clusterin_mean

- type: numeric
- level: visit
- definition: Mean Clusterin concentration in CSF.
- synonyms: ['Cluesterin mean', 'cluesterin mean', 'clusterin_mean']

### clusterin_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for Clusterin
- synonyms: ['Clusterin plate', 'clusterin plate', 'Clusterin_plate', 'clusterin_plate']

### csf_abeta38

- type: numeric
- level: visit
- definition: CSF Aβ38 level, ELISA assay.
- synonyms: ['CSF_Abeta38', 'ELISA Aβ38', 'ELISA CSF AB38', 'csf_abeta38', 'CSF Abeta38', 'csf abeta38', 'CSF_ABETA38']

### csf_abeta38norm

- type: numeric
- level: visit
- definition: Indicator of whether Aβ38 was within the normal reference range.
- synonyms: ['CSF_Abeta38Norm', 'csf_abeta38norm', 'CSF Abeta38Norm', 'csf abeta38norm', 'CSF_ABETA38NORM']

### csf_abeta40

- type: numeric
- level: visit
- definition: CSF Aβ40 level, ELISA assay.
- synonyms: ['CSF_Abeta40', 'ELISA Aβ40', 'ELISA CSF AB40', 'csf_abeta40', 'CSF Abeta40', 'csf abeta40', 'CSF_ABETA40']

### csf_abeta40norm

- type: numeric
- level: visit
- definition: Indicator of whether Aβ40 was within the normal reference range.
- synonyms: ['CSF_Abeta40Norm', 'csf_abeta40norm', 'CSF Abeta40Norm', 'csf abeta40norm', 'CSF_ABETA40NORM']

### csf_abeta42

- type: numeric
- level: visit
- definition: CSF Aβ42 level, ELISA assay.
- synonyms: ['CSF_Abeta42', 'CSF Abeta42', 'ELISA Aβ42', 'ELISA CSF AB42', 'csf_abeta42', 'csf abeta42', 'CSF_ABETA42']

### csf_abeta42norm

- type: numeric
- level: visit
- definition: Indicator of whether Aβ42 was within the normal reference range.
- synonyms: ['CSF_Abeta42Norm', 'csf_abeta42norm', 'CSF Abeta42Norm', 'csf abeta42norm', 'CSF_ABETA42NORM']

### csf_albumin

- type: numeric
- level: visit
- definition: Albumin level in CSF.
- synonyms: ['CSF_Albumin', 'CSF Albumin', 'csf_albumin', 'csf albumin', 'CSF_ALBUMIN']

### csf_albuminnorm

- type: numeric
- level: visit
- definition: Indicator of whether Albumin was within the normal reference range.
- synonyms: ['CSF_AlbuminNorm', 'CSF Albumin Normal', 'csf_albuminnorm', 'CSF AlbuminNorm', 'csf albuminnorm', 'CSF_ALBUMINNORM']

### csf_alphasyn

- type: numeric
- level: visit
- definition: CSF Alphasynuclein level. 
- synonyms: ['CSF_Alphasyn', 'CSF Alphasynuclein', 'csf_alphasyn', 'CSF Alphasyn', 'csf alphasyn', 'CSF_ALPHASYN']

### csf_alphasynnorm

- type: numeric
- level: visit
- definition: Indicator of whether Alphasynuclein was within the normal reference range.
- synonyms: ['CSF_AlphasynNorm', 'csf_alphasynnorm', 'CSF AlphasynNorm', 'csf alphasynnorm', 'CSF_ALPHASYNNORM']

### csf_glu

- type: numeric
- level: visit
- definition: Glucose level in CSF.
- synonyms: ['CSF_Glu', 'CSF Glucose', 'csf_glu', 'CSF Glu', 'csf glu', 'CSF_GLU']

### csf_glunorm

- type: numeric
- level: visit
- definition: Indicator of whether Glucose was within the normal reference range.
- synonyms: ['CSF_GluNorm', 'CSF Glucose Normal', 'csf_glunorm', 'CSF GluNorm', 'csf glunorm', 'CSF_GLUNORM']

### csf_leukoc

- type: numeric
- level: visit
- definition: Leukocyte count in CSF.
- synonyms: ['CSF_Leukoc', 'csf_leukoc', 'CSF Leukoc', 'csf leukoc', 'CSF_LEUKOC']

### csf_leukocnorm

- type: numeric
- level: visit
- definition: Indicator of whether Leukocytes was within the normal reference range.
- synonyms: ['CSF_LeukocNorm', 'csf_leukocnorm', 'CSF LeukocNorm', 'csf leukocnorm', 'CSF_LEUKOCNORM']

### csf_nfl

- type: numeric
- level: visit
- definition: ELISA Neurofilament Light (NFL) concentration in CSF.
- synonyms: ['CSF_NFL', 'ELISA NFL', 'ELISA CSF NFL', 'ELISA Neurofilament Light', 'csf_nfl', 'CSF NFL', 'csf nfl']

### csf_nflnorm

- type: numeric
- level: visit
- definition: Indicator of whether Neurofilament Light was within the normal reference range.
- synonyms: ['CSF_NFLNorm', 'csf_nflnorm', 'CSF NFLNorm', 'csf nflnorm', 'CSF_NFLNORM']

### csf_ptau

- type: numeric
- level: visit
- definition: CSF Phospho Tau level.
- synonyms: ['CSF_Ptau', 'CSF Phospho Tau', 'csf_ptau', 'CSF Ptau', 'csf ptau', 'CSF_PTAU', 'pTau']

### csf_ptaunorm

- type: numeric
- level: visit
- definition: Indicator of whether Phospho Tau was within the normal reference range.
- synonyms: ['CSF_PtauNorm', 'csf_ptaunorm', 'CSF PtauNorm', 'csf ptaunorm', 'CSF_PTAUNORM']

### csf_totprot

- type: numeric
- level: visit
- definition: Total Protein level in CSF.
- synonyms: ['CSF_TotProt', 'CSF Total Protein', 'csf_totprot', 'CSF TotProt', 'csf totprot', 'CSF_TOTPROT']

### csf_totprotnorm

- type: numeric
- level: visit
- definition: Indicator of whether Total Protein was within the normal reference range.
- synonyms: ['CSF_TotProtNorm', 'csf_totprotnorm', 'CSF TotProtNorm', 'csf totprotnorm', 'CSF_TOTPROTNORM']

### csf_tottau

- type: numeric
- level: visit
- definition: CSF Total Tau level.
- synonyms: ['CSF_TotTau', 'CSF Total Tau', 'csf_tottau', 'CSF TotTau', 'csf tottau', 'CSF_TOTTAU']

### csf_tottaunorm

- type: numeric
- level: visit
- definition: Indicator of whether Total Tau was within the normal reference range.
- synonyms: ['CSF_TotTauNorm', 'csf_tottaunorm', 'CSF TotTauNorm', 'csf tottaunorm', 'CSF_TOTTAUNORM']

### date

- type: date
- level: visit
- definition: Date when the CSF assessment was performed.
- synonyms: ['Date', 'date', 'DATE']

### fractalkin_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for Fractalkine concentration in CSF.
- synonyms: ['Fractalkin CV', 'fractalkin cv', 'Fractalkin_cv', 'fractalkin_cv']

### fractalkin_date

- type: date
- level: visit
- definition: Date when the Fractalkine measurement was obtained.
- synonyms: ['Fractalkine date', 'fractalkin date', 'Fractalkin_date', 'fractalkin_date']

### fractalkin_mean

- type: numeric
- level: visit
- definition: Mean Fractalkine concentration in CSF.
- synonyms: ['Fractalkin mean', 'fractalkin mean', 'Fractalkin_mean', 'fractalkin_mean']

### fractalkin_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for Fractalkine
- synonyms: ['Fractalkine plate', 'Fractalkin_plate', 'fractalkin_plate']

### freeze_thaw_cycles

- type: numeric
- level: visit
- definition: Number of freeze-thaw cycles undergone by the CSF sample.
- synonyms: ['freeze_thaw_cycles', 'freeze thaw cycles', 'Freeze Thaw Cycles', 'FREEZE_THAW_CYCLES']

### ifn_gamma_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for IFN gamma concentration in CSF.
- synonyms: ['IFN_gamma CV', 'ifn_gamma cv', 'IFN gamma CV', 'ifn gamma cv', 'IFN_gamma_cv', 'ifn_gamma_cv']

### ifn_gamma_date

- type: date
- level: visit
- definition: Date when the IFN gamma measurement was obtained.
- synonyms: ['IFN_gamma date', 'ifn_gamma date', 'IFN gamma date', 'ifn gamma date', 'IFN_gamma_date', 'ifn_gamma_date']

### ifn_gamma_mean

- type: numeric
- level: visit
- definition: Mean IFN gamma concentration in CSF.
- synonyms: ['IFN_gamma mean', 'ifn_gamma mean', 'IFN gamma mean', 'ifn gamma mean', 'IFN_gamma_mean', 'ifn_gamma_mean']

### ifn_gamma_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for IFN gamma
- synonyms: ['IFN_gamma plate', 'ifn_gamma plate', 'IFN gamma plate', 'ifn gamma plate', 'IFN_gamma_plate', 'ifn_gamma_plate']

### ifnb_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for IFNb concentration in CSF.
- synonyms: ['IFNb CV', 'ifnb cv', 'IFNb_cv', 'ifnb_cv']

### ifnb_date

- type: date
- level: visit
- definition: Date when the IFNb measurement was obtained.
- synonyms: ['IFNb date', 'ifnb date', 'IFNb_date', 'ifnb_date']

### ifnb_mean

- type: numeric
- level: visit
- definition: Mean IFNb concentration in CSF.
- synonyms: ['IFNb mean', 'Interferon beta mean', 'IFN-β', 'ifnb mean', 'IFNb_mean', 'ifnb_mean']

### ifnb_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for IFNb
- synonyms: ['IFNb plate', 'ifnb plate', 'IFNb_plate', 'ifnb_plate']

### il10_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for IL10 concentration in CSF.
- synonyms: ['IL10 CV', 'il10 cv', 'IL10_cv', 'il10_cv']

### il10_date

- type: date
- level: visit
- definition: Date when the IL10 measurement was obtained.
- synonyms: ['IL10 date', 'il10 date', 'IL10_date', 'il10_date']

### il10_mean

- type: numeric
- level: visit
- definition: Mean IL10 concentration in CSF.
- synonyms: ['IL10 mean', 'Interleukin-10 mean', 'IL-10', 'il10 mean', 'IL10_mean', 'il10_mean']

### il10_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for IL10
- synonyms: ['IL10 plate', 'il10 plate', 'IL10_plate', 'il10_plate']

### il12p70_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for IL12p70 concentration in CSF.
- synonyms: ['IL12p70 CV', 'il12p70 cv', 'IL12p70_cv', 'il12p70_cv']

### il12p70_date

- type: date
- level: visit
- definition: Date when the IL12p70 measurement was obtained.
- synonyms: ['IL12p70 date', 'il12p70 date', 'IL12p70_date', 'il12p70_date']

### il12p70_mean

- type: numeric
- level: visit
- definition: Mean IL12p70 concentration in CSF.
- synonyms: ['IL12p70 mean', 'Interleukin-12 p70 mean', 'IL-12p70', 'il12p70 mean', 'IL12p70_mean', 'il12p70_mean']

### il12p70_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for IL12p70
- synonyms: ['IL12p70 plate', 'il12p70 plate', 'IL12p70_plate', 'il12p70_plate']

### il13_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for IL13 concentration in CSF.
- synonyms: ['IL13 CV', 'il13 cv', 'IL13_cv', 'il13_cv']

### il13_date

- type: date
- level: visit
- definition: Date when the IL13 measurement was obtained.
- synonyms: ['IL13 date', 'il13 date', 'IL13_date', 'il13_date']

### il13_mean

- type: numeric
- level: visit
- definition: Mean IL13 concentration in CSF.
- synonyms: ['IL13 mean', 'il13 mean', 'Interleukin-13 mean', 'IL-13', 'IL13_mean', 'il13_mean']

### il13_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for IL13
- synonyms: ['IL13 plate', 'il13 plate', 'IL13_plate', 'il13_plate']

### il18_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for IL18 concentration in CSF.
- synonyms: ['IL18 CV', 'il18 cv', 'IL18_cv', 'il18_cv']

### il18_date

- type: date
- level: visit
- definition: Date when the IL18 measurement was obtained.
- synonyms: ['IL18 date', 'il18 date', 'IL18_date', 'il18_date']

### il18_mean

- type: numeric
- level: visit
- definition: Mean IL18 concentration in CSF.
- synonyms: ['IL18 mean', 'il18 mean', 'Interleukin-18 mean', 'IL-18', 'IL18_mean', 'il18_mean']

### il18_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for IL18
- synonyms: ['IL18 plate', 'il18 plate', 'IL18_plate', 'il18_plate']

### il1b_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for IL1b concentration in CSF.
- synonyms: ['IL1b CV', 'il1b cv', 'IL1b_cv', 'il1b_cv']

### il1b_date

- type: date
- level: visit
- definition: Date when the IL1b measurement was obtained.
- synonyms: ['IL1b date', 'il1b date', 'IL1b_date', 'il1b_date']

### il1b_mean

- type: numeric
- level: visit
- definition: Mean IL1b concentration in CSF.
- synonyms: ['IL1b mean', 'Interleukin-1 beta', 'IL-1β', 'il1b mean', 'IL1b_mean', 'il1b_mean']

### il1b_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for IL1b
- synonyms: ['IL1b plate', 'il1b plate', 'IL1b_plate', 'il1b_plate']

### il6_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for IL6 concentration in CSF.
- synonyms: ['IL6 CV', 'il6 cv', 'IL6_cv', 'il6_cv']

### il6_date

- type: date
- level: visit
- definition: Date when the IL6 measurement was obtained.
- synonyms: ['IL6 date', 'il6 date', 'IL6_date', 'il6_date']

### il6_mean

- type: numeric
- level: visit
- definition: Mean IL6 concentration in CSF.
- synonyms: ['IL6 mean', 'Interleukin-6 mean', 'IL-6', 'il6 mean', 'IL6_mean', 'il6_mean']

### il6_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for IL6
- synonyms: ['IL6 plate', 'il6 plate', 'IL6_plate', 'il6_plate']

### label

- type: text
- level: visit
- definition: Label identifying the CSF biochemistry record.
- logic: COALESCE(@Field2, @Field1)
- synonyms: ['Label', 'label', 'LABEL']

### mcp1_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for MCP1 concentration in CSF.
- synonyms: ['MCP1 CV', 'Monocyte chemoattractant protein-1 CV', 'mcp1 cv', 'MCP1_cv', 'mcp1_cv']

### mcp1_date

- type: date
- level: visit
- definition: Date when the MCP1 measurement was obtained.
- synonyms: ['MCP1 date', 'Monocyte chemoattractant protein-1 date', 'MCP1_date', 'mcp1_date']

### mcp1_mean

- type: numeric
- level: visit
- definition: Mean MCP1 concentration in CSF.
- synonyms: ['MCP1 mean', 'Monocyte chemoattractant protein-1 mean', 'mcp1 mean', 'MCP1_mean', 'mcp1_mean']

### mcp1_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for MCP1
- synonyms: ['MCP1 plate', 'Monocyte chemoattractant protein-1 plate', 'mcp1 plate', 'MCP1_plate', 'mcp1_plate']

### mmp9_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for MMP9 concentration in CSF.
- synonyms: ['MMP9 CV', 'mmp9 cv', 'MMP9_cv', 'mmp9_cv']

### mmp9_date

- type: date
- level: visit
- definition: Date when the MMP9 measurement was obtained.
- synonyms: ['MMP9 date', 'mmp9 date', 'MMP9_date', 'mmp9_date']

### mmp9_mean

- type: numeric
- level: visit
- definition: Mean MMP9 concentration in CSF.
- synonyms: ['MMP9 mean', 'Matrix metallopeptidase 9 mean', 'mmp9 mean', 'MMP9_mean', 'mmp9_mean']

### mmp9_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for MMP9
- synonyms: ['MMP9 plate', 'mmp9 plate', 'MMP9_plate', 'mmp9_plate']

### msd_20_x_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for Mesoscale 20 X concentration in CSF.
- synonyms: ['MSD_20_X CV', 'msd_20_x cv', 'MSD 20 X CV', 'msd 20 x cv', 'MSD_20_X_cv', 'msd_20_x_cv']

### msd_20_x_date

- type: date
- level: visit
- definition: Date when the Mesoscale 20 X measurement was obtained.
- synonyms: ['MSD_20_X date', 'msd_20_x date', 'MSD 20 X date', 'msd 20 x date', 'MSD_20_X_date', 'msd_20_x_date']

### msd_20_x_mean

- type: numeric
- level: visit
- definition: Mean Mesoscale 20 X concentration in CSF.
- synonyms: ['MSD_20_X mean', 'msd_20_x mean', 'MSD 20 X mean', 'msd 20 x mean', 'MSD_20_X_mean', 'msd_20_x_mean']

### msd_20_x_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for Mesoscale 20 X
- synonyms: ['MSD_20_X plate', 'msd_20_x plate', 'MSD 20 X plate', 'msd 20 x plate', 'MSD_20_X_plate', 'msd_20_x_plate']

### msd_ab_38_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for Mesoscale Aß 38 concentration in CSF.
- synonyms: ['MSD_AB_38 CV', 'msd_ab_38 cv', 'MSD AB 38 CV', 'msd ab 38 cv', 'MSD_AB_38_cv', 'msd_ab_38_cv']

### msd_ab_38_date

- type: date
- level: visit
- definition: Date when the Mesoscale Aß 38 measurement was obtained.
- synonyms: ['MSD_AB_date CV', 'msd_ab_date cv', 'MSD AB date CV', 'msd ab date cv', 'MSD_AB_38_date', 'msd_ab_38_date']

### msd_ab_38_mean

- type: numeric
- level: visit
- definition: Mean Mesoscale Aß 38 concentration in CSF.
- synonyms: ['MSD_AB_38 mean', 'msd_ab_38 mean', 'MSD AB 38 mean', 'msd ab 38 mean', 'MSD_AB_38_mean', 'msd_ab_38_mean']

### msd_ab_38_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for Mesoscale Aß 38
- synonyms: ['MSD_AB_date plate', 'msd_ab_date plate', 'MSD AB date plate', 'msd ab date plate', 'MSD_AB_38_plate', 'msd_ab_38_plate']

### msd_ab_40_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for Mesoscale Aß 40 concentration in CSF.
- synonyms: ['MSD_AB_40 CV', 'msd_ab_40 cv', 'MSD AB 40 CV', 'msd ab 40 cv', 'MSD_AB_40_cv', 'msd_ab_40_cv']

### msd_ab_40_date

- type: date
- level: visit
- definition: Date when the Mesoscale Aß 40 measurement was obtained.
- synonyms: ['MSD_AB_40 date', 'msd_ab_40 date', 'MSD AB 40 date', 'msd ab 40 date', 'MSD_AB_40_date', 'msd_ab_40_date']

### msd_ab_40_mean

- type: numeric
- level: visit
- definition: Mean Mesoscale Aß 40 concentration in CSF.
- synonyms: ['MSD_AB_40 mean', 'msd_ab_40 mean', 'MSD AB 40 mean', 'msd ab 40 mean', 'MSD_AB_40_mean', 'msd_ab_40_mean']

### msd_ab_40_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for Mesoscale Aß 40
- synonyms: ['MSD_AB_40 plate', 'msd_ab_40 plate', 'MSD AB 40 plate', 'msd ab 40 plate', 'MSD_AB_40_plate', 'msd_ab_40_plate']

### msd_ab_42_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for Mesoscale Aß 42 concentration in CSF.
- synonyms: ['MSD_AB_42 CV', 'msd_ab_42 cv', 'MSD AB 42 CV', 'msd ab 42 cv', 'MSD_AB_42_cv', 'msd_ab_42_cv']

### msd_ab_42_date

- type: date
- level: visit
- definition: Date when the Mesoscale Aß 42 measurement was obtained.
- synonyms: ['MSD_AB_42 date', 'msd_ab_42 date', 'MSD AB 42 date', 'msd ab 42 date', 'MSD_AB_42_date', 'msd_ab_42_date']

### msd_ab_42_mean

- type: numeric
- level: visit
- definition: Mean Mesoscale Aß 42 concentration in CSF.
- synonyms: ['MSD_AB_42 mean', 'msd_ab_42 mean', 'MSD AB 42 mean', 'msd ab 42 mean', 'MSD_AB_42_mean', 'msd_ab_42_mean']

### msd_ab_42_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for Mesoscale Aß 42
- synonyms: ['MSD_AB_42 plate', 'msd_ab_42 plate', 'MSD AB 42 plate', 'msd ab 42 plate', 'MSD_AB_42_plate', 'msd_ab_42_plate']

### msd_gfap_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for Mesoscale GFAP concentration in CSF.
- synonyms: ['MSD_GFAP CV', 'msd_gfap cv', 'MSD GFAP CV', 'msd gfap cv', 'MSD_GFAP_cv', 'msd_gfap_cv']

### msd_gfap_date

- type: date
- level: visit
- definition: Date when the Mesoscale GFAP measurement was obtained.
- synonyms: ['MSD_GFAP date', 'msd_gfap date', 'MSD GFAP date', 'msd gfap date', 'MSD_GFAP_date', 'msd_gfap_date']

### msd_gfap_mean

- type: numeric
- level: visit
- definition: Mean Mesoscale GFAP concentration in CSF.
- synonyms: ['MSD_GFAP_mean', 'Glial fibrillary acidic protein', 'Mesoscale GFAP mean', 'msd_gfap_mean', 'MSD GFAP mean', 'msd gfap mean']

### msd_gfap_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for Mesoscale GFAP
- synonyms: ['MSD_GFAP plate', 'msd_gfap plate', 'MSD GFAP plate', 'msd gfap plate', 'MSD_GFAP_plate', 'msd_gfap_plate']

### msd_mmp2_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for Mesoscale MMP2 concentration in CSF.
- synonyms: ['MSD_MMP2 CV', 'msd_mmp2 cv', 'MSD MMP2 CV', 'msd mmp2 cv', 'MSD_MMP2_cv', 'msd_mmp2_cv']

### msd_mmp2_date

- type: date
- level: visit
- definition: Date when the Mesoscale MMP2 measurement was obtained.
- synonyms: ['MSD_MMP2 date', 'msd_mmp2 date', 'MSD MMP2 date', 'msd mmp2 date', 'MSD_MMP2_date', 'msd_mmp2_date']

### msd_mmp2_mean

- type: numeric
- level: visit
- definition: Mean Mesoscale MMP2 concentration in CSF.
- synonyms: ['MSD_MMP2_mean', 'Matrix metalloproteinase-2 mean', 'msd_mmp2_mean', 'MSD MMP2 mean', 'msd mmp2 mean']

### msd_mmp2_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for Mesoscale MMP2
- synonyms: ['MSD_MMP2 plate', 'msd_mmp2 plate', 'MSD MMP2 plate', 'msd mmp2 plate', 'MSD_MMP2_plate', 'msd_mmp2_plate']

### msd_nfl_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for Mesoscale Nf L concentration in CSF.
- synonyms: ['MSD_NfL CV', 'msd_nfl cv', 'MSD NfL CV', 'msd nfl cv', 'MSD_NfL_cv', 'msd_nfl_cv']

### msd_nfl_date

- type: date
- level: visit
- definition: Date when the Mesoscale Nf L measurement was obtained.
- synonyms: ['MSD_NfL date', 'msd_nfl date', 'MSD NfL date', 'msd nfl date', 'MSD_NfL_date', 'msd_nfl_date']

### msd_nfl_mean

- type: numeric
- level: visit
- definition: Mean Mesoscale Nf L concentration in CSF.
- synonyms: ['MSD_NfL mean', 'Mesoscale NfL mean', 'Neurofilament light chain mean', 'msd_nfl mean', 'MSD NfL mean', 'msd nfl mean', 'MSD_NfL_mean', 'msd_nfl_mean']

### msd_nfl_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for Mesoscale Nf L
- synonyms: ['MSD_NfL plate', 'msd_nfl plate', 'MSD NfL plate', 'msd nfl plate', 'MSD_NfL_plate', 'msd_nfl_plate']

### msd_pdgfrbeta_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for Mesoscale PDGFRBETA concentration in CSF.
- synonyms: ['MSD_PDGFRBETA CV', 'msd_pdgfrbeta cv', 'MSD PDGFRBETA CV', 'msd pdgfrbeta cv', 'MSD_PDGFRBETA_cv', 'msd_pdgfrbeta_cv']

### msd_pdgfrbeta_date

- type: date
- level: visit
- definition: Date when the Mesoscale PDGFRBETA measurement was obtained.
- synonyms: ['MSD_PDGFRBETA date', 'msd_pdgfrbeta date', 'MSD PDGFRBETA date', 'msd pdgfrbeta date', 'MSD_PDGFRBETA_date', 'msd_pdgfrbeta_date']

### msd_pdgfrbeta_mean

- type: numeric
- level: visit
- definition: Mean Mesoscale PDGFRBETA concentration in CSF.
- synonyms: ['MSD_PDGFRBETA_mean', 'Mesoscale PDGFRBETA mean', 'PDGFR-beta', 'Platelet-derived growth factor receptor beta mean', 'msd_pdgfrbeta_mean', 'MSD PDGFRBETA mean', 'msd pdgfrbeta mean']

### msd_pdgfrbeta_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for Mesoscale PDGFRBETA
- synonyms: ['MSD_PDGFRBETA plate', 'msd_pdgfrbeta plate', 'MSD PDGFRBETA plate', 'msd pdgfrbeta plate', 'MSD_PDGFRBETA_plate', 'msd_pdgfrbeta_plate']

### msd_x_34_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for Mesoscale X 34 concentration in CSF.
- synonyms: ['MSD_X_34 CV', 'msd_x_34 cv', 'MSD X 34 CV', 'msd x 34 cv', 'MSD_X_34_cv', 'msd_x_34_cv']

### msd_x_34_date

- type: date
- level: visit
- definition: Date when the Mesoscale X 34 measurement was obtained.
- synonyms: ['MSD_X_34 date', 'msd_x_34 date', 'MSD X 34 date', 'msd x 34 date', 'MSD_X_34_date', 'msd_x_34_date']

### msd_x_34_mean

- type: numeric
- level: visit
- definition: Mean Mesoscale X 34 concentration in CSF.
- synonyms: ['MSD_X_34 mean', 'msd_x_34 mean', 'MSD X 34 mean', 'msd x 34 mean', 'MSD_X_34_mean', 'msd_x_34_mean']

### msd_x_34_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for Mesoscale X 34
- synonyms: ['MSD_X_34 plate', 'msd_x_34 plate', 'MSD X 34 plate', 'msd x 34 plate', 'MSD_X_34_plate', 'msd_x_34_plate']

### msd_x_40_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for Mesoscale X 40 concentration in CSF.
- synonyms: ['MSD_X_40 CV', 'msd_x_40 cv', 'MSD X 40 CV', 'msd x 40 cv', 'MSD_X_40_cv', 'msd_x_40_cv']

### msd_x_40_date

- type: date
- level: visit
- definition: Date when the Mesoscale X 40 measurement was obtained.
- synonyms: ['MSD_X_40 date', 'msd_x_40 date', 'MSD X 40 date', 'msd x 40 date', 'MSD_X_40_date', 'msd_x_40_date']

### msd_x_40_mean

- type: numeric
- level: visit
- definition: Mean Mesoscale X 40 concentration in CSF.
- synonyms: ['MSD_X_40 mean', 'msd_x_40 mean', 'MSD X 40 mean', 'msd x 40 mean', 'MSD_X_40_mean', 'msd_x_40_mean']

### msd_x_40_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for Mesoscale X 40
- synonyms: ['MSD_X_40 plate', 'msd_x_40 plate', 'MSD X 40 plate', 'msd x 40 plate', 'MSD_X_40_plate', 'msd_x_40_plate']

### n

- type: categorical
- level: visit
- definition: Derived neurodegeneration classification based on total tau thresholds. Cutoff values are subject- and date-specific, with a change in cutoff values implemented from 2020-10-01 onwards. For dates before 2020-10-01, the cutoff is 378 pg/mL; for dates on or after 2020-10-01, the cutoff is 228 pg/mL.
- values:
  - 1
  - 0
- logic: CASE WHEN @expdate < '2020-10-01' and @csf_tottau >= 378 then 1
				WHEN @expdate >= '2020-10-01' and @csf_tottau > 228 then 1
				WHEN @csf_tottau is null then null 
				else 0
			END
- synonyms: ['N', 'n']

### ng_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for NG concentration in CSF.
- synonyms: ['NG CV', 'ng cv', 'NG_cv', 'ng_cv']

### ng_date

- type: date
- level: visit
- definition: Date when the NG measurement was obtained.
- synonyms: ['NG date', 'ng date', 'NG_date', 'ng_date']

### ng_mean

- type: numeric
- level: visit
- definition: Mean NG concentration in CSF.
- synonyms: ['NG mean', 'Neurogranin mean', 'NGRN', 'ng mean', 'NG_mean', 'ng_mean']

### ng_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for NG
- synonyms: ['NG plate', 'ng plate', 'NG_plate', 'ng_plate']

### plgf_date

- type: date
- level: visit
- definition: Date when the Pl GF measurement was obtained.
- synonyms: ['PlGF date', 'plgf date', 'PlGF_date', 'plgf_date']

### plgf_mean

- type: numeric
- level: visit
- definition: Mean PlGF concentration in CSF.
- synonyms: ['PlGF mean', 'Placental growth factor mean', 'plgf mean', 'PlGF_mean', 'plgf_mean']

### plgf_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for Pl GF
- synonyms: ['PlGF plate', 'plgf plate', 'PlGF_plate', 'plgf_plate']

### ratio_42_40

- type: numeric
- level: visit
- definition: Ratio of Mesoscale Aβ42/Aβ40.
- logic: @Field1/@Field2
- synonyms: ['Abeta 42/40 Ratio', 'abeta 42/40 ratio', 'abeta_42_40_ratio']

### t

- type: categorical
- level: visit
- definition: Derived tau classification based on phospho-tau thresholds from Innotest. Cutoff values are subject- and date-specific, with a change in cutoff values implemented from 2020-10-01 onwards. For dates before 2020-10-01, the cutoff is 66.5 pg/mL; for dates on or after 2020-10-01, the cutoff is 19 pg/mL.
- values:
  - 1
  - 0
- logic: (CASE WHEN @expdate < '2020-10-01' and @csf_ptau >= 66.5 then 1 
            /* New cutoff value from 2020-10-01 */
            WHEN @expdate >= '2020-10-01' and @csf_ptau >= 19 then 1 
            WHEN  @csf_ptau is null then null 
            else 0 end)
- synonyms: ['T', 't']

### timp1_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for TIMP1 concentration in CSF.
- synonyms: ['TIMP1 CV', 'timp1 cv', 'TIMP1_cv', 'timp1_cv']

### timp1_date

- type: date
- level: visit
- definition: Date when the TIMP1 measurement was obtained.
- synonyms: ['TIMP1 date', 'timp1 date', 'TIMP1_date', 'timp1_date']

### timp1_mean

- type: numeric
- level: visit
- definition: Mean TIMP1 concentration in CSF.
- synonyms: ['TIMP1 mean', 'Tissue inhibitor of metalloproteinases 1 mean', 'TIMP-1', 'timp1 mean', 'TIMP1_mean', 'timp1_mean']

### timp1_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for TIMP1
- synonyms: ['TIMP1 plate', 'timp1 plate', 'TIMP1_plate', 'timp1_plate']

### timp2_date

- type: date
- level: visit
- definition: Date when the TIMP-2 measurement was obtained.
- synonyms: ['TIMP-2 date', 'timp-2 date', 'TIMP2_date', 'timp2_date']

### timp2_mean

- type: numeric
- level: visit
- definition: Mean TIMP-2 concentration in CSF.
- synonyms: ['TIMP-2 mean', 'Tissue inhibitor of metalloproteinases-2 mean', 'timp-2 mean', 'TIMP2_mean', 'timp2_mean']

### timp2_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for TIMP-2
- synonyms: ['TIMP2_plate', 'timp2_plate', 'timp2 plate', 'Timp2 Plate', 'TIMP2_PLATE']

### tnfa_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for TNFa concentration in CSF.
- synonyms: ['TNFa CV', 'Tumor necrosis factor alpha CV', 'tnfa cv', 'TNFa_cv', 'tnfa_cv']

### tnfa_date

- type: date
- level: visit
- definition: Date when the TNFa measurement was obtained.
- synonyms: ['TNFa date', 'tnfa date', 'TNFa_date', 'tnfa_date']

### tnfa_mean

- type: numeric
- level: visit
- definition: Mean TNFa concentration in CSF.
- synonyms: ['TNFa mean', 'Tumor necrosis factor alpha mean', 'TNF-α', 'tnfa mean', 'TNFa_mean', 'tnfa_mean']

### tnfa_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for TNFa
- synonyms: ['TNFa plate', 'tnfa plate', 'TNFa_plate', 'tnfa_plate']

### trem2_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for TREM2 concentration in CSF.
- synonyms: ['TREM2 CV', 'trem2 cv', 'TREM2_cv', 'trem2_cv']

### trem2_date

- type: date
- level: visit
- definition: Date when the TREM2 measurement was obtained.
- synonyms: ['TREM2 date', 'trem2 date', 'TREM2_date', 'trem2_date']

### trem2_mean

- type: numeric
- level: visit
- definition: Mean TREM2 concentration in CSF.
- synonyms: ['TREM2 mean', 'Triggering receptor expressed on myeloid cells 2 mean', 'sTREM2', 'trem2 mean', 'TREM2_mean', 'trem2_mean']

### trem2_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for TREM2
- synonyms: ['TREM2 plate', 'trem2 plate', 'TREM2_plate', 'trem2_plate']

### tube_type

- type: text
- level: visit
- definition: Type of collection tube used for the CSF sample.
- synonyms: ['tube_type', 'tube type', 'Tube Type', 'TUBE_TYPE']

### tyro3_date

- type: date
- level: visit
- definition: Date when the Tyro3 measurement was obtained.
- synonyms: ['Tyro3 date', 'tyro3 date', 'tyro3_date']

### tyro3_mean

- type: numeric
- level: visit
- definition: Mean Tyro3 concentration in CSF.
- synonyms: ['Tyro3 mean', 'Tyrosine-protein kinase receptor mean', 'tyro3 mean', 'tyro3_mean']

### tyro3_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for Tyro3
- synonyms: ['Tyro3 plate', 'tyro3 plate', 'tyro3_plate']

### ugot_bd_tau_carboxylated_csf_mean

- type: numeric
- level: visit
- definition: Mean CSF BD-Tau carboxylated concentration (UGOT assay).
- synonyms: ['UGOT_BD_Tau_carboxylated_csf_mean', 'ugot_bd_tau_carboxylated_csf_mean', 'UGOT BD-Tau carboxylated csf mean', 'ugot bd tau carboxylated csf mean']

### ugot_gap43_csf_mean

- type: numeric
- level: visit
- definition: CSF biochemistry measure for CSF GAP43 mean (UGOT).
- synonyms: ['UGOT_GAP43_csf_mean', 'ugot_gap43_csf_mean', 'UGOT GAP43 csf mean', 'ugot gap43 csf mean']

### ugot_nptx1_mean

- type: numeric
- level: visit
- definition: CSF biochemistry measure for CSF NPTX1 mean (UGOT).
- synonyms: ['UGOT_NPTX1_mean', 'ugot_nptx1_mean', 'UGOT NPTX1 mean', 'ugot nptx1 mean']

### ugot_nptxr_mean

- type: numeric
- level: visit
- definition: CSF biochemistry measure for CSF NPTXR mean (UGOT).
- synonyms: ['UGOT_NPTXR_mean', 'ugot_nptxr_mean', 'UGOT NPTXR mean', 'ugot nptxr mean']

### ugot_p181_carboxylated_csf_mean

- type: numeric
- level: visit
- definition: CSF biochemistry measure for CSF p181 carboxylated mean (UGOT).
- synonyms: ['UGOT_p181_carboxylated_csf_mean', 'ugot_p181_carboxylated_csf_mean', 'UGOT p181 carboxylated csf mean', 'ugot p181 carboxylated csf mean']

### ugot_p181_dyed_csf_mean

- type: numeric
- level: visit
- definition: CSF biochemistry measure for CSF p181 dyed mean (UGOT).
- synonyms: ['UGOT_p181_dyed_csf_mean', 'ugot_p181_dyed_csf_mean', 'UGOT p181 dyed csf mean', 'ugot p181 dyed csf mean']

### ugot_p217_csf_mean

- type: numeric
- level: visit
- definition: CSF biochemistry measure for CSF p217 mean (UGOT).
- synonyms: ['UGOT_p217_csf_mean', 'ugot_p217_csf_mean', 'UGOT p217 csf mean', 'ugot p217 csf mean']

### ugot_p231_carboxylated_csf_mean

- type: numeric
- level: visit
- definition: CSF biochemistry measure for CSF p231 carboxylated mean (UGOT).
- synonyms: ['UGOT_p231_carboxylated_csf_mean', 'ugot_p231_carboxylated_csf_mean', 'UGOT p231 carboxylated csf mean', 'ugot p231 carboxylated csf mean']

### ugot_p231_dyed_csf_mean

- type: numeric
- level: visit
- definition: CSF biochemistry measure for CSF p231 dyed mean (UGOT).
- synonyms: ['UGOT_p231_dyed_csf_mean', 'ugot_p231_dyed_csf_mean', 'UGOT p231 dyed csf mean', 'ugot p231 dyed csf mean']

### vegf_a_date

- type: date
- level: visit
- definition: Date when the VEGF A measurement was obtained.
- synonyms: ['VEGF_A date', 'vegf_a date', 'VEGF A date', 'vegf a date', 'VEGF_A_date', 'vegf_a_date']

### vegf_a_mean

- type: numeric
- level: visit
- definition: Mean VEGF-A concentration in CSF.
- synonyms: ['VEGF_A mean', 'Vascular endothelial growth factor A mean', 'VEGF-A', 'vegf_a mean', 'VEGF A mean', 'vegf a mean', 'VEGF_A_mean', 'vegf_a_mean']

### vegf_a_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for VEGF A
- synonyms: ['VEGF_A plate', 'vegf_a plate', 'VEGF A plate', 'vegf a plate', 'VEGF_A_plate', 'vegf_a_plate']

### vegf_c_date

- type: date
- level: visit
- definition: Date when the VEGF C measurement was obtained.
- synonyms: ['VEGF_C date', 'vegf_c date', 'VEGF C date', 'vegf c date', 'VEGF_C_date', 'vegf_c_date']

### vegf_c_mean

- type: numeric
- level: visit
- definition: Mean VEGF C concentration in CSF.
- synonyms: ['VEGF_C mean', 'Vascular endothelial growth factor C mean', 'VEGF-C', 'vegf_c mean', 'VEGF C mean', 'vegf c mean', 'VEGF_C_mean', 'vegf_c_mean']

### vegf_c_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for VEGF C
- synonyms: ['VEGF_C plate', 'vegf_c plate', 'VEGF C plate', 'vegf c plate', 'VEGF_C_plate', 'vegf_c_plate']

### ykl40_cv

- type: numeric
- level: visit
- definition: Coefficient of variation for YKL-40 concentration in CSF.
- synonyms: ['YKL40 CV', 'YKL-40 CV', 'ykl40 cv', 'YKL40_cv', 'ykl40_cv']

### ykl40_date

- type: date
- level: visit
- definition: Date when the YKL-40 measurement was obtained.
- synonyms: ['YKL40 date', 'YKL-40 date', 'ykl40 date', 'YKL40_date', 'ykl40_date']

### ykl40_mean

- type: numeric
- level: visit
- definition: Mean YKL-40 concentration in CSF.
- synonyms: ['YKL40 mean', 'YKL-40 mean', 'ykl40 mean', 'YKL40_mean', 'ykl40_mean']

### ykl40_plate

- type: numeric
- level: visit
- definition: Plate number of the assay run for YKL-40
- synonyms: ['YKL40 plate', 'YKL-40 plate', 'ykl40 plate', 'YKL40_plate', 'ykl40_plate']
