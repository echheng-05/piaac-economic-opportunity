# Beyond Family Background: An International Analysis of Economic Opportunity
**Emma Chheng | BUAN 314/370 | December 2026**

This project uses the OECD PIAAC Cycle 1 Round 1 public-use files for France, Spain, Germany and the United States to examine the relationship between educational background, adult skills and relative hourly earnings rank. Both targets and six predictors were approved by the student. The technical analysis is complete, and the presentation was waived per the student's update.

## Deliverables
- **[Static report (PDF)](report/report.pdf)** — paper compiled in Overleaf.
- **[Interactive report (GitHub Pages)](https://echheng-05.github.io/piaac-economic-opportunity/)** — [standalone HTML source](docs/index.html).
- **[Replication instructions](replication/README.md)** — code, data retrieval, generated tables and figures.
- **[Personal postmortem](documentation/postmortem.md)** — student ratings and reflections, with evidence.
- [Static paper source](main.tex), [references](references.bib) and [sections](sections/).
- [Literature search log](documentation/literature_log.md), [prompt log](documentation/prompt_log.md), [model plan](documentation/model_plan.md), [EDA plan](documentation/eda_plan.md), [proposal](documentation/proposal.md).
- [Data provenance](documentation/data_provenance.md), [codebook](documentation/codebook.md), [wrangling log](documentation/wrangling_log.md) and [technical verification](documentation/verification.md).

Repository: https://github.com/echheng-05/piaac-economic-opportunity

## Problem statements
- Descriptive: How does relative hourly earnings rank differ by parental education, respondents' own education, adult skills and learning behavior in France, Spain, Germany and the United States, among adults with reported earnings in the OECD PIAAC Cycle 1 sample?
- Predictive: Using education, parental education, numeracy, readiness to learn, age group and country, how well can two linear regressions estimate an adult's hourly earnings decile and identify whether the adult falls in the top two deciles at survey time? This is a classroom, same-survey estimate, not an individual future-income forecast.
- Prescriptive: How should workforce policymakers allocate a limited adult-education and training budget across eligible groups to improve future economic opportunity and access to learning, within available resources? This remains a proposal.

## Project layout
- `main.tex`, `references.bib`, `sections/` — editable paper with author-year citations, numbered equations and auto-generated tables.
- `replication/code/` — numbered scripts; `replication/output/` — aggregate tables, LaTeX tables and figures; `replication/data/` — instructions to obtain the microdata.
- `documentation/` — provenance, codebook, audit, wrangling, plans and real available prompt log.
- `docs/index.html` — standalone interactive report; no public microdata.

**Source and license:** OECD PIAAC Cycle 1; [official download page](https://www.oecd.org/en/data/datasets/piaac-1st-cycle-database.html) and [terms](https://www.oecd.org/en/about/terms-conditions.html). Keep raw and respondent-level processed data out of the public repository. Direct official download script and recorded hashes provided. See [provenance](documentation/data_provenance.md) and [replication instructions](replication/README.md).

## AI-use statement
ChatGPT located the data and literature, suggested design choices, wrote and ran the reproducible scripts, checked the technical results, built charts and reports, and drafted initial interpretations and a literature synthesis from verified abstracts. Emma confirmed the countries, outcomes and predictors, supplied the files, reviewed results, chose affordable adult education and practical numeracy skills training as the policy recommendation, and revised the conclusion in Overleaf. She supplied her reflections and task ratings, and ChatGPT edited their presentation. The assistant performed the technical checks; independent data reproduction, comprehensive full-paper reading, and student-authored pre-fit hypotheses are not claimed. The available prompt log is incomplete for earlier exchanges. See the [AI-use disclosure in the paper](report/report.pdf) and [postmortem](documentation/postmortem.md).
