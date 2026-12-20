# Analysis codebook
Official February 2023 international codebook: sheet Variables and Values. Original variables are named below. Literal letter missing codes (e.g. V, D, R, N, A, U) and blanks are not treated as measurements. Selected categorical codes outside documented valid values become missing.

| Processed variable | OECD source | Type and units | Valid values / transformation |
|---|---|---|---|
| country | CNTRYID | Nominal | France 250, Spain 724, Germany 276, US 840 |
| earnings_decile | EARNHRDCL | Ordered rank, decile | 1 = lowest, 10 = highest, hourly earnings excluding bonuses for wage and salary earners; within-country |
| parent_education | PARED | Ordered category | 1 neither parent upper secondary; 2 at least one secondary/post-secondary non-tertiary; 3 at least one tertiary |
| education | EDCAT6 | Ordered category | 1 below upper secondary; 2–3 upper secondary/post-secondary non-tertiary; 4–7 tertiary |
| age_group | AGEG10LFS | Ordered age band | 1 16–24; 2 25–34; 3 35–44; 4 45–54; 5 55–65 |
| gender | GENDER_R | Nominal | 1 male; 2 female (source coding) |
| readiness | READYTOLEARN | Numeric index | Derived readiness-to-learn index; observed values may be negative (not a percentage) |
| training | NFE12 | Binary categorical | Yes=1 / No=0 participation in non-formal education in 12 months preceding survey |
| literacy | PVLIT1–PVLIT10 | Numeric scale summary, points | Arithmetic mean of ten supplied plausible values, all ten must be present; educational descriptive proxy, not individual test score |
| numeracy | PVNUM1–PVNUM10 | Numeric scale summary, points | Same as literacy, for numeracy |
| top_earner | derived from EARNHRDCL | Binary, 0/1 | 1 if decile 9 or 10; 0 otherwise |
| numeracy_10 | numeracy | Numeric, tens of scale points | numeracy divided by 10 (retained for optional exploration) |
| literacy_10 | literacy | Numeric, tens of scale points | literacy divided by 10 |
| training_yes | NFE12/ training | Binary, 0/1 | 1 if Yes; 0 if No |

Raw SEQID checked with CNTRYID for duplicates but excluded from the processed data and never published. Raw audit reports all original columns separately: pandas type, blank count, possible missing tokens. Possible missing tokens in full raw columns are an audit flag rather than a blanket interpretation, because country-coded text columns may contain valid strings.

## Measurement cautions
The OECD advises that plausible values are imputed proficiency distributions, not individual test scores. Means of all ten are used only as simplified classroom exploratory summaries. A formal PIAAC analysis would use each plausible-value replicate separately, design weights and replicate weights, then pool estimates and account for imputation and sampling uncertainty. The student approved numeracy as an explanatory measure in the classroom model. This is not an individual test-score model and is not suitable for individual eligibility screening. Survey weights are not applied; results describe the observed complete-case sample only.
