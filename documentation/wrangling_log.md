# Wrangling log

| country | step | before | removed | after | reason |
| --- | --- | --- | --- | --- | --- |
| France | Select columns; convert documented missing tokens to NA; harmonize categories; calculate PV means | 6993 | 0 | 6993 | Retain common measures; original raw files untouched |
| France | Exclude missing or invalid earnings_decile | 6993 | 3213 | 3780 | Use one consistent complete-case sample; no missing records imputed |
| France | Exclude missing or invalid parent_education | 3780 | 612 | 3168 | Use one consistent complete-case sample; no missing records imputed |
| France | Exclude missing or invalid education | 3168 | 1 | 3167 | Use one consistent complete-case sample; no missing records imputed |
| France | Exclude missing or invalid age_group | 3167 | 0 | 3167 | Use one consistent complete-case sample; no missing records imputed |
| France | Exclude missing or invalid gender | 3167 | 0 | 3167 | Use one consistent complete-case sample; no missing records imputed |
| France | Exclude missing or invalid readiness | 3167 | 16 | 3151 | Use one consistent complete-case sample; no missing records imputed |
| France | Exclude missing or invalid training | 3151 | 24 | 3127 | Use one consistent complete-case sample; no missing records imputed |
| France | Exclude missing or invalid literacy | 3127 | 1 | 3126 | Use one consistent complete-case sample; no missing records imputed |
| France | Exclude missing or invalid numeracy | 3126 | 0 | 3126 | Use one consistent complete-case sample; no missing records imputed |
| France | Derive binary top-earner and scaled skill predictors | 3126 | 0 | 3126 | Top earners: hourly deciles 9 and 10; skills expressed in 10-point increments |
| Spain | Select columns; convert documented missing tokens to NA; harmonize categories; calculate PV means | 6055 | 0 | 6055 | Retain common measures; original raw files untouched |
| Spain | Exclude missing or invalid earnings_decile | 6055 | 3546 | 2509 | Use one consistent complete-case sample; no missing records imputed |
| Spain | Exclude missing or invalid parent_education | 2509 | 68 | 2441 | Use one consistent complete-case sample; no missing records imputed |
| Spain | Exclude missing or invalid education | 2441 | 1 | 2440 | Use one consistent complete-case sample; no missing records imputed |
| Spain | Exclude missing or invalid age_group | 2440 | 0 | 2440 | Use one consistent complete-case sample; no missing records imputed |
| Spain | Exclude missing or invalid gender | 2440 | 0 | 2440 | Use one consistent complete-case sample; no missing records imputed |
| Spain | Exclude missing or invalid readiness | 2440 | 10 | 2430 | Use one consistent complete-case sample; no missing records imputed |
| Spain | Exclude missing or invalid training | 2430 | 9 | 2421 | Use one consistent complete-case sample; no missing records imputed |
| Spain | Exclude missing or invalid literacy | 2421 | 0 | 2421 | Use one consistent complete-case sample; no missing records imputed |
| Spain | Exclude missing or invalid numeracy | 2421 | 0 | 2421 | Use one consistent complete-case sample; no missing records imputed |
| Spain | Derive binary top-earner and scaled skill predictors | 2421 | 0 | 2421 | Top earners: hourly deciles 9 and 10; skills expressed in 10-point increments |
| Germany | Select columns; convert documented missing tokens to NA; harmonize categories; calculate PV means | 5465 | 0 | 5465 | Retain common measures; original raw files untouched |
| Germany | Exclude missing or invalid earnings_decile | 5465 | 2013 | 3452 | Use one consistent complete-case sample; no missing records imputed |
| Germany | Exclude missing or invalid parent_education | 3452 | 212 | 3240 | Use one consistent complete-case sample; no missing records imputed |
| Germany | Exclude missing or invalid education | 3240 | 0 | 3240 | Use one consistent complete-case sample; no missing records imputed |
| Germany | Exclude missing or invalid age_group | 3240 | 0 | 3240 | Use one consistent complete-case sample; no missing records imputed |
| Germany | Exclude missing or invalid gender | 3240 | 0 | 3240 | Use one consistent complete-case sample; no missing records imputed |
| Germany | Exclude missing or invalid readiness | 3240 | 0 | 3240 | Use one consistent complete-case sample; no missing records imputed |
| Germany | Exclude missing or invalid training | 3240 | 128 | 3112 | Use one consistent complete-case sample; no missing records imputed |
| Germany | Exclude missing or invalid literacy | 3112 | 0 | 3112 | Use one consistent complete-case sample; no missing records imputed |
| Germany | Exclude missing or invalid numeracy | 3112 | 0 | 3112 | Use one consistent complete-case sample; no missing records imputed |
| Germany | Derive binary top-earner and scaled skill predictors | 3112 | 0 | 3112 | Top earners: hourly deciles 9 and 10; skills expressed in 10-point increments |
| United States | Select columns; convert documented missing tokens to NA; harmonize categories; calculate PV means | 5010 | 0 | 5010 | Retain common measures; original raw files untouched |
| United States | Exclude missing or invalid earnings_decile | 5010 | 2153 | 2857 | Use one consistent complete-case sample; no missing records imputed |
| United States | Exclude missing or invalid parent_education | 2857 | 90 | 2767 | Use one consistent complete-case sample; no missing records imputed |
| United States | Exclude missing or invalid education | 2767 | 0 | 2767 | Use one consistent complete-case sample; no missing records imputed |
| United States | Exclude missing or invalid age_group | 2767 | 0 | 2767 | Use one consistent complete-case sample; no missing records imputed |
| United States | Exclude missing or invalid gender | 2767 | 0 | 2767 | Use one consistent complete-case sample; no missing records imputed |
| United States | Exclude missing or invalid readiness | 2767 | 0 | 2767 | Use one consistent complete-case sample; no missing records imputed |
| United States | Exclude missing or invalid training | 2767 | 46 | 2721 | Use one consistent complete-case sample; no missing records imputed |
| United States | Exclude missing or invalid literacy | 2721 | 0 | 2721 | Use one consistent complete-case sample; no missing records imputed |
| United States | Exclude missing or invalid numeracy | 2721 | 0 | 2721 | Use one consistent complete-case sample; no missing records imputed |
| United States | Derive binary top-earner and scaled skill predictors | 2721 | 0 | 2721 | Top earners: hourly deciles 9 and 10; skills expressed in 10-point increments |

All counts reconcile; exclusions are sequential and disjoint.
