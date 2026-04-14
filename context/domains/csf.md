# Domain: csf

## Variables

### a

- type: categorical
- level: visit
- definition: TODO: Define semantic meaning.
- values:
  - 1
  - 0
- logic: case when @msd_ab_42_mean/@msd_ab_40_mean <= 0.0774 then 1 when @msd_ab_42_mean/@msd_ab_40_mean is null then null else 0 END
- synonyms: ['A_ratio', 'a_ratio', 'A ratio', 'a ratio', 'a']

### a_hierarchical

- type: categorical
- level: visit
- definition: TODO: Define semantic meaning.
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
- definition: TODO: Define semantic meaning.
- values:
  - 1
  - 0
- logic: (CASE WHEN @csf_abeta42 < abeta_cutoff(@subject_label, @expdate) then 1  when @csf_abeta42 is null then null else 0 end)
- synonyms: ['A_innotest', 'a_innotest', 'A innotest', 'a innotest', 'a_inno']

### a_ratio

- type: categorical
- level: visit
- definition: TODO: Define semantic meaning.
- values:
  - 1
  - 0
- logic: case when @msd_ab_42_mean/@msd_ab_40_mean <= 0.0774 then 1 when @msd_ab_42_mean/@msd_ab_40_mean is null then null else 0 END
- synonyms: ['A_ratio', 'a_ratio', 'A ratio', 'a ratio']

### abeta_cutoff

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- logic: abeta_cutoff(@subject_label, @expdate)
- synonyms: ['Abeta cutoff', 'abeta cutoff', 'abeta_cutoff']

### age

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- logic: CAST(COALESCE(FLOOR(CAST((CAST(((@Field1) - (@Field2))AS FLOAT4)/365) AS numeric)),FLOOR((EXTRACT(YEAR FROM @Field1)) - (@Field3))) AS numeric)
- synonyms: ['Age', 'age', 'AGE']

### albumin_ratio

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF/Plasma Albumin Ratio', 'csf/plasma albumin ratio', 'ALBUMIN_RATIO', 'albumin_ratio']

### alpha2m_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['alpha-2-macroglobulin date', 'alpha2M_date', 'alpha2m_date']

### alpha2m_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['alpha-2-macroglobulin mean', 'alpha2M_mean', 'alpha2m_mean']

### alpha2m_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['alpha2M_plate', 'alpha2m_plate', 'alpha2m plate', 'Alpha2M Plate', 'ALPHA2M_PLATE']

### atn

- type: categorical
- level: visit
- definition: TODO: Define semantic meaning.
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
- definition: TODO: Define semantic meaning.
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
- definition: TODO: Define semantic meaning.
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
- definition: TODO: Define semantic meaning.
- synonyms: ['Axl date', 'axl date', 'axl_date']

### axl_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Axl mean', 'axl mean', 'axl_mean']

### axl_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Axl plate', 'axl plate', 'axl_plate']

### bace_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['BACE CV', 'bace cv', 'BACE_cv', 'bace_cv']

### bace_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['BACE date', 'bace date', 'BACE_date', 'bace_date']

### bace_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['BACE mean', 'bace mean', 'BACE_mean', 'bace_mean']

### bace_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['BACE plate', 'bace plate', 'BACE_plate', 'bace_plate']

### clusterin_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Clusterin CV', 'clusterin cv', 'Clusterin_cv', 'clusterin_cv']

### clusterin_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Clusterin date', 'clusterin date', 'Clusterin_date', 'clusterin_date']

### clusterin_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Cluesterin mean', 'cluesterin mean', 'clusterin_mean']

### clusterin_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Clusterin plate', 'clusterin plate', 'Clusterin_plate', 'clusterin_plate']

### csf_abeta38

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_Abeta38', 'csf_abeta38', 'CSF Abeta38', 'csf abeta38', 'CSF_ABETA38']

### csf_abeta38norm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_Abeta38Norm', 'csf_abeta38norm', 'CSF Abeta38Norm', 'csf abeta38norm', 'CSF_ABETA38NORM']

### csf_abeta40

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_Abeta40', 'csf_abeta40', 'CSF Abeta40', 'csf abeta40', 'CSF_ABETA40']

### csf_abeta40norm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_Abeta40Norm', 'csf_abeta40norm', 'CSF Abeta40Norm', 'csf abeta40norm', 'CSF_ABETA40NORM']

### csf_abeta42

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_Abeta42', 'csf_abeta42', 'CSF Abeta42', 'csf abeta42', 'CSF_ABETA42']

### csf_abeta42norm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_Abeta42Norm', 'csf_abeta42norm', 'CSF Abeta42Norm', 'csf abeta42norm', 'CSF_ABETA42NORM']

### csf_albumin

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_Albumin', 'csf_albumin', 'CSF Albumin', 'csf albumin', 'CSF_ALBUMIN']

### csf_albuminnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_AlbuminNorm', 'csf_albuminnorm', 'CSF AlbuminNorm', 'csf albuminnorm', 'CSF_ALBUMINNORM']

### csf_alphasyn

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_Alphasyn', 'csf_alphasyn', 'CSF Alphasyn', 'csf alphasyn', 'CSF_ALPHASYN']

### csf_alphasynnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_AlphasynNorm', 'csf_alphasynnorm', 'CSF AlphasynNorm', 'csf alphasynnorm', 'CSF_ALPHASYNNORM']

### csf_glu

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_Glu', 'csf_glu', 'CSF Glu', 'csf glu', 'CSF_GLU']

### csf_glunorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_GluNorm', 'csf_glunorm', 'CSF GluNorm', 'csf glunorm', 'CSF_GLUNORM']

### csf_leukoc

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_Leukoc', 'csf_leukoc', 'CSF Leukoc', 'csf leukoc', 'CSF_LEUKOC']

### csf_leukocnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_LeukocNorm', 'csf_leukocnorm', 'CSF LeukocNorm', 'csf leukocnorm', 'CSF_LEUKOCNORM']

### csf_nfl

- type: float
- level: visit
- definition: ELISA Neurofilament Light (NFL) concentration in CSF. NFL is a marker of axonal damage and neurodegeneration.
- synonyms: ['CSF_NFL', 'csf_nfl', 'CSF NFL', 'csf nfl']

### csf_nflnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_NFLNorm', 'csf_nflnorm', 'CSF NFLNorm', 'csf nflnorm', 'CSF_NFLNORM']

### csf_ptau

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_Ptau', 'csf_ptau', 'CSF Ptau', 'csf ptau', 'CSF_PTAU', 'pTau']

### csf_ptaunorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_PtauNorm', 'csf_ptaunorm', 'CSF PtauNorm', 'csf ptaunorm', 'CSF_PTAUNORM']

### csf_totprot

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_TotProt', 'csf_totprot', 'CSF TotProt', 'csf totprot', 'CSF_TOTPROT']

### csf_totprotnorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_TotProtNorm', 'csf_totprotnorm', 'CSF TotProtNorm', 'csf totprotnorm', 'CSF_TOTPROTNORM']

### csf_tottau

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_TotTau', 'csf_tottau', 'CSF TotTau', 'csf tottau', 'CSF_TOTTAU']

### csf_tottaunorm

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['CSF_TotTauNorm', 'csf_tottaunorm', 'CSF TotTauNorm', 'csf tottaunorm', 'CSF_TOTTAUNORM']

### date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Date', 'date', 'DATE']

### fractalkin_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Fractalkin CV', 'fractalkin cv', 'Fractalkin_cv', 'fractalkin_cv']

### fractalkin_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Fractalkin date', 'fractalkin date', 'Fractalkin_date', 'fractalkin_date']

### fractalkin_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Fractalkin mean', 'fractalkin mean', 'Fractalkin_mean', 'fractalkin_mean']

### fractalkin_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Fractalkin plate', 'fractalkin plate', 'Fractalkin_plate', 'fractalkin_plate']

### freeze_thaw_cycles

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['freeze_thaw_cycles', 'freeze thaw cycles', 'Freeze Thaw Cycles', 'FREEZE_THAW_CYCLES']

### ifn_gamma_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IFN_gamma CV', 'ifn_gamma cv', 'IFN gamma CV', 'ifn gamma cv', 'IFN_gamma_cv', 'ifn_gamma_cv']

### ifn_gamma_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IFN_gamma date', 'ifn_gamma date', 'IFN gamma date', 'ifn gamma date', 'IFN_gamma_date', 'ifn_gamma_date']

### ifn_gamma_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IFN_gamma mean', 'ifn_gamma mean', 'IFN gamma mean', 'ifn gamma mean', 'IFN_gamma_mean', 'ifn_gamma_mean']

### ifn_gamma_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IFN_gamma plate', 'ifn_gamma plate', 'IFN gamma plate', 'ifn gamma plate', 'IFN_gamma_plate', 'ifn_gamma_plate']

### ifnb_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IFNb CV', 'ifnb cv', 'IFNb_cv', 'ifnb_cv']

### ifnb_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IFNb date', 'ifnb date', 'IFNb_date', 'ifnb_date']

### ifnb_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IFNb mean', 'ifnb mean', 'IFNb_mean', 'ifnb_mean']

### ifnb_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IFNb plate', 'ifnb plate', 'IFNb_plate', 'ifnb_plate']

### il10_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL10 CV', 'il10 cv', 'IL10_cv', 'il10_cv']

### il10_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL10 date', 'il10 date', 'IL10_date', 'il10_date']

### il10_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL10 mean', 'il10 mean', 'IL10_mean', 'il10_mean']

### il10_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL10 plate', 'il10 plate', 'IL10_plate', 'il10_plate']

### il12p70_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL12p70 CV', 'il12p70 cv', 'IL12p70_cv', 'il12p70_cv']

### il12p70_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL12p70 date', 'il12p70 date', 'IL12p70_date', 'il12p70_date']

### il12p70_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL12p70 mean', 'il12p70 mean', 'IL12p70_mean', 'il12p70_mean']

### il12p70_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL12p70 plate', 'il12p70 plate', 'IL12p70_plate', 'il12p70_plate']

### il13_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL13 CV', 'il13 cv', 'IL13_cv', 'il13_cv']

### il13_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL13 date', 'il13 date', 'IL13_date', 'il13_date']

### il13_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL13 mean', 'il13 mean', 'IL13_mean', 'il13_mean']

### il13_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL13 plate', 'il13 plate', 'IL13_plate', 'il13_plate']

### il18_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL18 CV', 'il18 cv', 'IL18_cv', 'il18_cv']

### il18_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL18 date', 'il18 date', 'IL18_date', 'il18_date']

### il18_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL18 mean', 'il18 mean', 'IL18_mean', 'il18_mean']

### il18_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL18 plate', 'il18 plate', 'IL18_plate', 'il18_plate']

### il1b_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL1b CV', 'il1b cv', 'IL1b_cv', 'il1b_cv']

### il1b_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL1b date', 'il1b date', 'IL1b_date', 'il1b_date']

### il1b_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL1b mean', 'il1b mean', 'IL1b_mean', 'il1b_mean']

### il1b_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL1b plate', 'il1b plate', 'IL1b_plate', 'il1b_plate']

### il6_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL6 CV', 'il6 cv', 'IL6_cv', 'il6_cv']

### il6_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL6 date', 'il6 date', 'IL6_date', 'il6_date']

### il6_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL6 mean', 'il6 mean', 'IL6_mean', 'il6_mean']

### il6_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['IL6 plate', 'il6 plate', 'IL6_plate', 'il6_plate']

### label

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- logic: COALESCE(@Field2, @Field1)
- synonyms: ['Label', 'label', 'LABEL']

### mcp1_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MCP1 CV', 'mcp1 cv', 'MCP1_cv', 'mcp1_cv']

### mcp1_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MCP1 date', 'mcp1 date', 'MCP1_date', 'mcp1_date']

### mcp1_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MCP1 mean', 'mcp1 mean', 'MCP1_mean', 'mcp1_mean']

### mcp1_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MCP1 plate', 'mcp1 plate', 'MCP1_plate', 'mcp1_plate']

### mmp9_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MMP9 CV', 'mmp9 cv', 'MMP9_cv', 'mmp9_cv']

### mmp9_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MMP9 date', 'mmp9 date', 'MMP9_date', 'mmp9_date']

### mmp9_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MMP9 mean', 'mmp9 mean', 'MMP9_mean', 'mmp9_mean']

### mmp9_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MMP9 plate', 'mmp9 plate', 'MMP9_plate', 'mmp9_plate']

### msd_20_x_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_20_X CV', 'msd_20_x cv', 'MSD 20 X CV', 'msd 20 x cv', 'MSD_20_X_cv', 'msd_20_x_cv']

### msd_20_x_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_20_X date', 'msd_20_x date', 'MSD 20 X date', 'msd 20 x date', 'MSD_20_X_date', 'msd_20_x_date']

### msd_20_x_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_20_X mean', 'msd_20_x mean', 'MSD 20 X mean', 'msd 20 x mean', 'MSD_20_X_mean', 'msd_20_x_mean']

### msd_20_x_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_20_X plate', 'msd_20_x plate', 'MSD 20 X plate', 'msd 20 x plate', 'MSD_20_X_plate', 'msd_20_x_plate']

### msd_ab_38_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_AB_38 CV', 'msd_ab_38 cv', 'MSD AB 38 CV', 'msd ab 38 cv', 'MSD_AB_38_cv', 'msd_ab_38_cv']

### msd_ab_38_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_AB_date CV', 'msd_ab_date cv', 'MSD AB date CV', 'msd ab date cv', 'MSD_AB_38_date', 'msd_ab_38_date']

### msd_ab_38_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_AB_38 mean', 'msd_ab_38 mean', 'MSD AB 38 mean', 'msd ab 38 mean', 'MSD_AB_38_mean', 'msd_ab_38_mean']

### msd_ab_38_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_AB_date plate', 'msd_ab_date plate', 'MSD AB date plate', 'msd ab date plate', 'MSD_AB_38_plate', 'msd_ab_38_plate']

### msd_ab_40_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_AB_40 CV', 'msd_ab_40 cv', 'MSD AB 40 CV', 'msd ab 40 cv', 'MSD_AB_40_cv', 'msd_ab_40_cv']

### msd_ab_40_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_AB_40 date', 'msd_ab_40 date', 'MSD AB 40 date', 'msd ab 40 date', 'MSD_AB_40_date', 'msd_ab_40_date']

### msd_ab_40_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_AB_40 mean', 'msd_ab_40 mean', 'MSD AB 40 mean', 'msd ab 40 mean', 'MSD_AB_40_mean', 'msd_ab_40_mean']

### msd_ab_40_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_AB_40 plate', 'msd_ab_40 plate', 'MSD AB 40 plate', 'msd ab 40 plate', 'MSD_AB_40_plate', 'msd_ab_40_plate']

### msd_ab_42_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_AB_42 CV', 'msd_ab_42 cv', 'MSD AB 42 CV', 'msd ab 42 cv', 'MSD_AB_42_cv', 'msd_ab_42_cv']

### msd_ab_42_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_AB_42 date', 'msd_ab_42 date', 'MSD AB 42 date', 'msd ab 42 date', 'MSD_AB_42_date', 'msd_ab_42_date']

### msd_ab_42_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_AB_42 mean', 'msd_ab_42 mean', 'MSD AB 42 mean', 'msd ab 42 mean', 'MSD_AB_42_mean', 'msd_ab_42_mean']

### msd_ab_42_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_AB_42 plate', 'msd_ab_42 plate', 'MSD AB 42 plate', 'msd ab 42 plate', 'MSD_AB_42_plate', 'msd_ab_42_plate']

### msd_gfap_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_NfL CV', 'msd_nfl cv', 'MSD NfL CV', 'msd nfl cv', 'MSD_GFAP_cv', 'msd_gfap_cv']

### msd_gfap_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_GFAP date', 'msd_gfap date', 'MSD GFAP date', 'msd gfap date', 'MSD_GFAP_date', 'msd_gfap_date']

### msd_gfap_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_GFAP_mean', 'msd_gfap_mean', 'MSD GFAP mean', 'msd gfap mean']

### msd_gfap_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_GFAP plate', 'msd_gfap plate', 'MSD GFAP plate', 'msd gfap plate', 'MSD_GFAP_plate', 'msd_gfap_plate']

### msd_mmp2_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_NfL CV', 'msd_nfl cv', 'MSD NfL CV', 'msd nfl cv', 'MSD_MMP2_cv', 'msd_mmp2_cv']

### msd_mmp2_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_MMP2 date', 'msd_mmp2 date', 'MSD MMP2 date', 'msd mmp2 date', 'MSD_MMP2_date', 'msd_mmp2_date']

### msd_mmp2_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_MMP2_mean', 'msd_mmp2_mean', 'MSD MMP2 mean', 'msd mmp2 mean']

### msd_mmp2_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_MMP2 plate', 'msd_mmp2 plate', 'MSD MMP2 plate', 'msd mmp2 plate', 'MSD_MMP2_plate', 'msd_mmp2_plate']

### msd_nfl_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_NfL CV', 'msd_nfl cv', 'MSD NfL CV', 'msd nfl cv', 'MSD_NfL_cv', 'msd_nfl_cv']

### msd_nfl_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_NfL date', 'msd_nfl date', 'MSD NfL date', 'msd nfl date', 'MSD_NfL_date', 'msd_nfl_date']

### msd_nfl_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_NfL mean', 'msd_nfl mean', 'MSD NfL mean', 'msd nfl mean', 'MSD_NfL_mean', 'msd_nfl_mean']

### msd_nfl_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_NfL plate', 'msd_nfl plate', 'MSD NfL plate', 'msd nfl plate', 'MSD_NfL_plate', 'msd_nfl_plate']

### msd_pdgfrbeta_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_NfL CV', 'msd_nfl cv', 'MSD NfL CV', 'msd nfl cv', 'MSD_PDGFRBETA_cv', 'msd_pdgfrbeta_cv']

### msd_pdgfrbeta_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_PDGFRBETA date', 'msd_pdgfrbeta date', 'MSD PDGFRBETA date', 'msd pdgfrbeta date', 'MSD_PDGFRBETA_date', 'msd_pdgfrbeta_date']

### msd_pdgfrbeta_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_PDGFRBETA_mean', 'msd_pdgfrbeta_mean', 'MSD PDGFRBETA mean', 'msd pdgfrbeta mean']

### msd_pdgfrbeta_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_PDGFRBETA plate', 'msd_pdgfrbeta plate', 'MSD PDGFRBETA plate', 'msd pdgfrbeta plate', 'MSD_PDGFRBETA_plate', 'msd_pdgfrbeta_plate']

### msd_x_34_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_X_34 CV', 'msd_x_34 cv', 'MSD X 34 CV', 'msd x 34 cv', 'MSD_X_34_cv', 'msd_x_34_cv']

### msd_x_34_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_X_34 date', 'msd_x_34 date', 'MSD X 34 date', 'msd x 34 date', 'MSD_X_34_date', 'msd_x_34_date']

### msd_x_34_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_X_34 mean', 'msd_x_34 mean', 'MSD X 34 mean', 'msd x 34 mean', 'MSD_X_34_mean', 'msd_x_34_mean']

### msd_x_34_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_X_34 plate', 'msd_x_34 plate', 'MSD X 34 plate', 'msd x 34 plate', 'MSD_X_34_plate', 'msd_x_34_plate']

### msd_x_40_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_X_40 CV', 'msd_x_40 cv', 'MSD X 40 CV', 'msd x 40 cv', 'MSD_X_40_cv', 'msd_x_40_cv']

### msd_x_40_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_X_40 date', 'msd_x_40 date', 'MSD X 40 date', 'msd x 40 date', 'MSD_X_40_date', 'msd_x_40_date']

### msd_x_40_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_X_40 mean', 'msd_x_40 mean', 'MSD X 40 mean', 'msd x 40 mean', 'MSD_X_40_mean', 'msd_x_40_mean']

### msd_x_40_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['MSD_X_40 plate', 'msd_x_40 plate', 'MSD X 40 plate', 'msd x 40 plate', 'MSD_X_40_plate', 'msd_x_40_plate']

### n

- type: categorical
- level: visit
- definition: TODO: Define semantic meaning.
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
- definition: TODO: Define semantic meaning.
- synonyms: ['NG CV', 'ng cv', 'NG_cv', 'ng_cv']

### ng_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['NG date', 'ng date', 'NG_date', 'ng_date']

### ng_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['NG mean', 'ng mean', 'NG_mean', 'ng_mean']

### ng_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['NG plate', 'ng plate', 'NG_plate', 'ng_plate']

### plgf_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['PlGF date', 'plgf date', 'PlGF_date', 'plgf_date']

### plgf_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['PlGF mean', 'plgf mean', 'PlGF_mean', 'plgf_mean']

### plgf_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['PlGF plate', 'plgf plate', 'PlGF_plate', 'plgf_plate']

### ratio_42_40

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- logic: @Field1/@Field2
- synonyms: ['Ratio 42/40', 'ratio 42/40', 'ratio_42_40']

### t

- type: categorical
- level: visit
- definition: TODO: Define semantic meaning.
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
- definition: TODO: Define semantic meaning.
- synonyms: ['TIMP1 CV', 'timp1 cv', 'TIMP1_cv', 'timp1_cv']

### timp1_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['TIMP1 date', 'timp1 date', 'TIMP1_date', 'timp1_date']

### timp1_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['TIMP1 mean', 'timp1 mean', 'TIMP1_mean', 'timp1_mean']

### timp1_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['TIMP1 plate', 'timp1 plate', 'TIMP1_plate', 'timp1_plate']

### timp2_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['TIMP-2 date', 'timp-2 date', 'TIMP2_date', 'timp2_date']

### timp2_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['TIMP-2 mean', 'timp-2 mean', 'TIMP2_mean', 'timp2_mean']

### timp2_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['TIMP2_plate', 'timp2_plate', 'timp2 plate', 'Timp2 Plate', 'TIMP2_PLATE']

### tnfa_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['TNFa CV', 'tnfa cv', 'TNFa_cv', 'tnfa_cv']

### tnfa_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['TNFa date', 'tnfa date', 'TNFa_date', 'tnfa_date']

### tnfa_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['TNFa mean', 'tnfa mean', 'TNFa_mean', 'tnfa_mean']

### tnfa_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['TNFa plate', 'tnfa plate', 'TNFa_plate', 'tnfa_plate']

### trem2_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['TREM2 CV', 'trem2 cv', 'TREM2_cv', 'trem2_cv']

### trem2_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['TREM2 date', 'trem2 date', 'TREM2_date', 'trem2_date']

### trem2_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['TREM2 mean', 'trem2 mean', 'TREM2_mean', 'trem2_mean']

### trem2_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['TREM2 plate', 'trem2 plate', 'TREM2_plate', 'trem2_plate']

### tube_type

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['tube_type', 'tube type', 'Tube Type', 'TUBE_TYPE']

### tyro3_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Tyro3 date', 'tyro3 date', 'tyro3_date']

### tyro3_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Tyro3 mean', 'tyro3 mean', 'tyro3_mean']

### tyro3_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['Tyro3 plate', 'tyro3 plate', 'tyro3_plate']

### ugot_bd_tau_carboxylated_csf_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['UGOT_BD_Tau_carboxylated_csf_mean', 'ugot_bd_tau_carboxylated_csf_mean', 'UGOT BD Tau carboxylated csf mean', 'ugot bd tau carboxylated csf mean']

### ugot_gap43_csf_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['UGOT_GAP43_csf_mean', 'ugot_gap43_csf_mean', 'UGOT GAP43 csf mean', 'ugot gap43 csf mean']

### ugot_nptx1_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['UGOT_NPTX1_mean', 'ugot_nptx1_mean', 'UGOT NPTX1 mean', 'ugot nptx1 mean']

### ugot_nptxr_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['UGOT_NPTXR_mean', 'ugot_nptxr_mean', 'UGOT NPTXR mean', 'ugot nptxr mean']

### ugot_p181_carboxylated_csf_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['UGOT_p181_carboxylated_csf_mean', 'ugot_p181_carboxylated_csf_mean', 'UGOT p181 carboxylated csf mean', 'ugot p181 carboxylated csf mean']

### ugot_p181_dyed_csf_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['UGOT_p181_dyed_csf_mean', 'ugot_p181_dyed_csf_mean', 'UGOT p181 dyed csf mean', 'ugot p181 dyed csf mean']

### ugot_p217_csf_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['UGOT_p217_csf_mean', 'ugot_p217_csf_mean', 'UGOT p217 csf mean', 'ugot p217 csf mean']

### ugot_p231_carboxylated_csf_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['UGOT_p231_carboxylated_csf_mean', 'ugot_p231_carboxylated_csf_mean', 'UGOT p231 carboxylated csf mean', 'ugot p231 carboxylated csf mean']

### ugot_p231_dyed_csf_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['UGOT_p231_dyed_csf_mean', 'ugot_p231_dyed_csf_mean', 'UGOT p231 dyed csf mean', 'ugot p231 dyed csf mean']

### vegf_a_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['VEGF_A date', 'vegf_a date', 'VEGF A date', 'vegf a date', 'VEGF_A_date', 'vegf_a_date']

### vegf_a_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['VEGF_A mean', 'vegf_a mean', 'VEGF A mean', 'vegf a mean', 'VEGF_A_mean', 'vegf_a_mean']

### vegf_a_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['VEGF_A plate', 'vegf_a plate', 'VEGF A plate', 'vegf a plate', 'VEGF_A_plate', 'vegf_a_plate']

### vegf_c_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['VEGF_C date', 'vegf_c date', 'VEGF C date', 'vegf c date', 'VEGF_C_date', 'vegf_c_date']

### vegf_c_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['VEGF_C mean', 'vegf_c mean', 'VEGF C mean', 'vegf c mean', 'VEGF_C_mean', 'vegf_c_mean']

### vegf_c_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['VEGF_C plate', 'vegf_c plate', 'VEGF C plate', 'vegf c plate', 'VEGF_C_plate', 'vegf_c_plate']

### ykl40_cv

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['YKL40 CV', 'ykl40 cv', 'YKL40_cv', 'ykl40_cv']

### ykl40_date

- type: date
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['YKL40 date', 'ykl40 date', 'YKL40_date', 'ykl40_date']

### ykl40_mean

- type: numeric
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['YKL40 mean', 'ykl40 mean', 'YKL40_mean', 'ykl40_mean']

### ykl40_plate

- type: text
- level: visit
- definition: TODO: Define semantic meaning.
- synonyms: ['YKL40 plate', 'ykl40 plate', 'YKL40_plate', 'ykl40_plate']
