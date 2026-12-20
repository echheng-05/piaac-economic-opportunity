# Proposal — author review required
**Beyond Family Background: An International Analysis of Economic Opportunity**

## Draft statements (rewrite in your own words)
- Descriptive: Education and workforce policymakers need to understand how hourly earnings rank (within-country deciles 1–10) differed with parental education, adult education, skills and learning behavior among wage and salary earners surveyed in France, Spain, Germany and the United States in PIAAC Cycle 1 (Round 1, 2011–12), to identify groups with comparatively limited economic opportunity.
- Predictive: At the time adults complete a workforce background questionnaire, policymakers want to estimate their relative hourly earnings decile and whether they are in deciles 9 or 10 from previously known educational background, numeracy proxy, readiness, age group and country. These cross-sectional illustrative estimates could help formulate hypotheses about groups, not make individual eligibility decisions or forecast future earnings.
- Prescriptive: Workforce-policy managers must decide how to allocate a limited adult-education and training budget across eligible groups, with an objective of improving expected future earnings opportunity and equitable access within the budget. The current data do not identify causal returns or program costs, so allocation optimization is future work.

## Viability scorecard
| Criterion | Rating | Evidence and resolution |
|---|---|---|
| Access | Pass | Four CSV uploads opened successfully; file sizes match the OECD directory. Student to personally verify the source links. |
| License | Concern, conservative resolution | OECD makes PUFs available for research; general terms allow use subject to extra restrictions. No original or derived respondent-level microdata included publicly; the download script uses official URLs. Student should confirm any country-specific conditions. |
| Relevance | Pass for proposed targets | EARNHRDCL exists in each file; no absolute cross-country income measure implied. Deciles 9–10 form the binary target. Proposed model predictors available in all files. |
| Granularity | Pass | One respondent per row, unique country/SEQID within the uploaded raw files. |
| Size | Pass | 23,523 original rows; 11,380 complete cases; each CSV has 1,328 columns. |
| Variable mix | Pass | Numeric: earnings rank, readiness, numeracy and literacy plausible-value means. Categories: country, parent education, education, age, training, top-earner indicator. |
| Correlation | Pass | Earnings rank correlates 0.365 with numeracy and 0.318 with literacy. Top-earner status correlates 0.291 and 0.252 respectively. Numeric target and binary target are directly related by construction, so their correlation is not evidence of an independent driver. |
| Documentation | Pass | International Codebook (Feb 2023) and list of missing variables uploaded. |
| Provenance | Pass with verification pending | Original OECD database and CSV directory found; exact size, checksum, row/column counts in file_facts.csv. The upload date is known; the actual original download timestamp is not. |

**Important design resolution:** Germany does not report YRSQUAL; Germany and USA do not report AGE_R. Retain EDCAT6 (3 broad levels) and AGEG10LFS. Use earnings deciles rather than continuous earnings. The OECD cautions against individual-level inference from PIAAC plausible values; use numeracy only as a simplified classroom association proxy as approved by the student; do not interpret it as an individual test score.

Student approved both hourly rank targets and the six predictors (parental education, own education, numeracy, readiness, age band, country) on Dec 19. Student reviewed findings and selected the policy recommendation; three statements use AI-assisted suggested wording.
