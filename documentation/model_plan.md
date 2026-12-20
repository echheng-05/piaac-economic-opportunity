# Model plan — student approved Dec 19
Proposed outcomes: hourly earnings decile (1–10) and top-earner (decile 9/10 = 1, otherwise 0). Earnings rank is ordinal; OLS treats the steps as equal for the purpose of a classroom approximation.
Proposed explanatory variables: own education, parental education, numeracy (mean of ten plausible values, a classroom proxy), readiness index, age band and country. Reference groups: respondent and parental education below upper secondary; age 16–24; France. Readiness and numeracy are numeric; education, age and country are categorical. Numeracy was explicitly approved but must not be interpreted as an individual test score. The model is an illustrative sample association only. No earnings-derived predictors used. Current wages are not future wages: the model is a same-survey cross-sectional teaching exercise.
The models were already fitted before student-authored hypotheses were supplied. The rationales below are suggested reasoning for student review, not a record of pre-fit expectations.

| Predictor | Candidate evidence | Suggested rationale (not a pre-fit prediction) |
|---|---|---|
| Parent education | q03 (group means) |Higher parental education may reflect early resources; positive association expected in principle. |
| Own education | q04 (group means) |Higher credentials and skills could open access to better-paid jobs. |
| Numeracy | q05 and q12 (skill-rank association) |Numeracy could be valued in skilled occupations; positive relationship. |
| Readiness | q06, q12 |Willingness to learn could accompany continued skills, although effect may be weak. |
| Age band | q09 |Age can proxy career experience; no monotonic effect guaranteed. |
| Country | q11 |Labor markets and retained sample composition differ; no directional ordering imposed. |

Student confirmed both targets and these predictors on Dec 19. Expected directions remain student-authored; do not invent pre-fit hypotheses. Run python replication/code/run_all.py --models. No holdout split; both OLS fit all complete cases with intercept. A 0.5 cutoff is used for the LPM; probabilities are never clipped. Review coefficients in units (one decile, or probability ×100 percentage points), fit, confusion matrix and majority-class baseline. Report why in-sample fit is not predictive validation.
