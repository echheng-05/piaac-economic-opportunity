# Postmortem evidence — BUAN 314/370

**Project:** Beyond Family Background: An International Analysis of Economic Opportunity  
**Student:** Emma Chheng  
**Record updated:** December 20, 2026

## Scope and counting rules

This is the factual evidence worksheet requested in Part 13.1, not a personal evaluation or a rewritten prompt history. It draws on the consolidated prompt log (`prompt_log_combined.md`, or `prompt_log.md` if saved under the course's required name), the local project copies of `wrangling_log.md` and `verification.md`, and the previously documented public repository check. No new live GitHub audit is claimed.

- Counts below are **minimum recoverable counts**, not complete conversation totals. An explicit user message, answer to a clarification question, or a separately identified attachment event counts as one interaction. A six-file upload counts as one interaction; the two model approval answers count separately. A message may support more than one task, so rows must not be added together.
- Only the specifically indexed interactions below are included in the counts. An assistant response without a separate student prompt is useful evidence, but not an additional prompt. Incomplete early exchanges and paraphrased summaries are not counted as invented individual messages.
- “No record” means the available material does not establish a count. It does not mean that no event occurred. A question, file re-download, clarification, or change in project scope is not automatically an assistant error or a failed checkpoint.
- Earlier entries are dated December 1–10 because the complete original transcript is unavailable. Later entries are dated December 19 in the consolidated log.

## Dated evidence index

| ID | Date | Consolidated log heading and recorded prompt/action | Recorded result |
|---|---|---|---|
| E01 | Dec 1–10 | Research interests and candidate questions: “I am an undergraduate business analytics student…” (partial excerpt) | Candidate research directions were proposed, including a question on parental education and adult earnings across countries. |
| E02 | Dec 1–10 | Data availability and research-question selection: “which topics would have sufficient data for my project. i like 4, 8” | Student narrowed the candidate topics and discussed data feasibility; PIAAC variables were proposed. |
| E03 | Dec 1–10 | Country selection, data access and variable documentation: “where do i find the list of missing variables in the PUFs” (recovered excerpt) | OECD documentation and country differences were discussed. |
| E04a | Dec 1–10 | Licensing and reproducibility: “how do i verify the licensing terms” (recovered fragment) | Data-sharing restrictions were discussed. |
| E04b | Dec 1–10 | Licensing and reproducibility: “do you think it will deduct points off of my project then since i can't put it in my github then it wont really replicable??” | Keep raw data local; provide provenance, download instructions and reproducible scripts. |
| E05 | Dec 1–10 | Clarifying requirements and planning the remaining work: “okay so what are all the things i need to ask my professor tomorrow so i can get everything everything from him before moving on to the rest of my project” | Questions to clarify were suggested. No meeting or instructor approval is verified. |
| E06 | Dec 19 | Instructions and planning: student asked about course instructions and timing. | Assistant reviewed directions and prompt logging. |
| E07 | Dec 19 | Research topic and accounts: “yes we are still doing that topic and did i not already give you the files? and no can you rewrite them for me in huma form and yes i have made accounts for both” | Reconfirmed topic; proposed earnings measures, requested raw files. Accounts were established by the student. |
| E08 | Dec 19 | Original sources: “i dont have access to them anymore are you able to tell me where i originally found them so that i can redownload them” | Assistant identified OECD Cycle 1 files and requested documentation. |
| E09 | Dec 19 | Actual upload: six attached files (one upload event). | Assistant inspected four CSVs and documentation, checked viability, identified missing measures, built the initial technical project, charts and HTML. |
| E10a | Dec 19 | Student decision: “Yes, keep all four countries and use earnings deciles” | Student confirmed four countries and earnings-decile outcomes. |
| E10b | Dec 19 | Student decision: “Yes, use these predictors” | Student approved highest parental education, own education, numeracy, readiness, age group and country. Assistant fitted the models. |
| E11 | Dec 19 | Technical verification and handoff: assistant continuation of E10, **not an additional prompt**. | Validation and fresh-copy test passed: 27 aggregate files matched. Local interactive browser test was unavailable at this stage. |
| E12a | Dec 19 | Submission guidance and revised draft: “okay after i fill in the author review stuff, what do i need to do” | Assistant guided completion and submission steps. |
| E12b | Dec 19 | Submission guidance and revised draft: “we dont have to do the presentation anymore also he gave us this, what is it” | Student communicated presentation waiver and supplied additional guidance; assistant revised the deliverables. |
| E13 | Dec 19 | Overleaf setup and student review: student shared a screenshot of compiled 20-page Overleaf draft. | Successful Overleaf compilation at that stage was visible. |
| E14a | Dec 19 | Student interpretation and policy choice: “the result show that there is some familial influence but personal education is definitely a leading factor in this case” (excerpt). | Student identified a pattern; assistant discussed findings and proposed policy options. |
| E14b | Dec 19 | Student interpretation and policy choice: “i do like a combination of 1 and 4” | Student chose affordable adult education and practical skills training; assistant suggested conclusion wording. |
| E14c | Dec 19 | Student interpretation and policy choice: “done” | Export subsequently contained the student's edited conclusion. |
| E15 | Dec 19 | Literature verification discussion and repository setup: student provided https://github.com/echheng-05/piaac-economic-opportunity. | Student created the public repository. |
| E16 | Dec 19 | Reconcile student-edited source: student uploaded exported Overleaf ZIP. | Assistant preserved student edits, reconciled source and publication links; no remote publication claimed then. |
| E18a | Dec 19 | Compilation and public publication: “what if i accidentally already uploaded that folder” | Student sought guidance on files already uploaded. |
| E18b | Dec 19 | Compilation and public publication: student supplied screenshot of public repository. | Evidence of the uploaded repository. |
| E18c | Dec 19 | Compilation and public publication: “wait do i not need to add the message add reproducible analysis and outputs?” | Student sought clarification about a commit message. |
| E18d | Dec 19 | Compilation and public publication: “how do i find the link to my page” | Assistant guided publication/link discovery. |
| E18e | Dec 19 | Compilation and public publication: “wow it's done!” | Student confirmed completion; assistant subsequently checked public site and repository, including explorer controls. |
| E19 | Dec 19 | Personal postmortem: student supplied ratings and personal reflection notes; later approved question 5. | Documented actual student assessments; no student-caught error was reported. Not counted as a prompt for the fifteen technical tasks. |

## Task-by-task tallies (Part 13.1)

All dates and supporting quotes are in the evidence index above. The first count column only counts explicit, task-relevant interactions named in that row. Follow-up questions and documented changes are listed separately from demonstrated mistakes.

| Task | Recoverable prompts / interactions | Asked again or corrected assistant | First-try checkpoint failures | Assistant errors caught by student | Loop back to earlier part |
|---|---|---|---|---|---|
| Brainstorming research questions | At least 2 (E01–E02, Dec 1–10) | 1 narrowing/follow-up question (E02); no documented correction | no record | no record | no record |
| Refining problem statements | At least 4 (E02, E07, E10a, E14b) | E02 narrowed interests; E10a and E14b were design/decision approvals, not corrections | no record | no record | no record |
| Searching for data | At least 3 (E02, E03, E08) | 1 repeated search/access request (E08); prior files were inaccessible, not a documented assistant mistake | no record | no record | Data sources revisited once (E08); formal failed viability loop not recorded |
| Checking data viability | At least 4 (E02, E03, E09, E10a) | no record of a student correction; assistant identified comparability issues (E09) | no record of failed formal gate | no record | no record of a failed formal gate/loop |
| Collecting data and recording provenance | At least 4 (E04a, E04b, E08, E09) | 1 licensing follow-up (E04b); 1 re-download request (E08) | no record | no record | 1 return to obtaining files (E08–E09) |
| Cleaning and preprocessing | At least 1 upload (E09); no separate cleaning prompt recovered | no record | no record; scripted validation passed (E11 and verification record) | no record | no record |
| Building the codebook | At least 2 (E03, E09) | no record | no record | no record | no record |
| Exploratory analysis | At least 2 (E09, E14a) | no record of a student correction; E14a was interpretation/discussion | no record | no record | no record |
| Prototyping visualizations | no separate task-specific prompt recorded; chart work followed E09 and was checked at E11 | no record | no record | no record | no record |
| Interactive HTML report | At least 2 publication interactions (E18d–E18e); initial interface built following E09 | no record of a student correction | initial browser test blocked (E11); later public test recorded (E18e). This is a technical test limitation, not a proven erroneous figure. | no record | no record |
| Regression models | 2 direct approval responses (E10a–E10b) | no record; both were assistant-requested design confirmations | no record of failed numerical fit; pre-fit student expectations were not supplied | no record | no record |
| Version control and GitHub | At least 6 (E07, E16, E18a–E18d) | 2 follow-up questions about upload/commit (E18a, E18c); E18d asked about publication link | public review recorded one genuine commit, not a multi-session history; first-try checkpoint timing no record | no record | no record |
| Replication package | At least 3 related interactions (E04b, E09, E17); no separate master-script rerun prompt recorded | 1 licensing/reproducibility follow-up (E04b) | no record of failed master-script test; 27 aggregate files matched (E11) | no record | see collection/provenance; no separate formal replication loop documented |
| Static report in LaTeX | At least 6 (E12a, E12c, E13, E14a, E14b, E17); E14c confirmed completion rather than requesting a new edit | E15 asked about literature verification; no documented student-caught error | local LaTeX initially needed repair (verification record, Dec 19); compiled Overleaf draft verified (E13) | no record | revised report after student policy selection and export (E14b, E17); no formal earlier-part loop documented |
| Preparing the presentation | 1 explicit scope-change message (E12b); presentation waived per student update | no record; waiver was communicated by student | not applicable to waived presentation | no record | no record |

## Corroborating technical records

- **Wrangling:** The local `wrangling_log.md` and `wrangling_steps.csv` contain 44 recorded country/step rows. Initial total: 23,523; excluded: 12,143; retained: 11,380. Final country counts: France 3,126; Spain 2,421; Germany 3,112; US 2,721. Sequential accounting reconciles. This evidence supports the assistant's technical work; it does not establish independent student approval of each exclusion.
- **Verification, Dec 19:** All scripted validation tests passed. The assistant compared 27 regenerated aggregate files byte-for-byte in a fresh independent local working copy. The network download itself and a complete fresh GitHub-clone replication were not tested in that record.
- **Publication, Dec 19 (E18e):** The student's Overleaf PDF was uploaded, public repository and Pages were checked by the assistant, and the two explorer filters were tested together. The recorded France/tertiary-parental-education selection returned 602 observations, mean earnings decile 6.67 and top-earner share 36.2%. Student-independent browser verification is not established. One genuine commit was visible at the recorded check; no fabricated or distributed commit history is claimed.
- **Not student-caught errors:** The assistant identified non-comparable/missing age and education fields, constraints involving plausible values, and the unavailable local browser test. The student explicitly said she did not personally catch a mistake; no error-correction quotation is invented. The local LaTeX issue, missing planned pre-fit expectations and one-commit history should not be portrayed as student-caught errors.

