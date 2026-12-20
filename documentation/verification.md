# Technical verification record (assistant)
December 19, 2026:
- Opened all four uploaded CSVs; 23,523 rows and 1,328 columns per country file. Verified unique CNTRYID/SEQID within each country and exact country ID.
- Checked the original file sizes against OECD CSV directory and recorded SHA-256 checksums.
- The cleaning ledger reconciles exactly: 12,143 rows removed, 11,380 complete cases.
- All scripted validation checks passed, including documented category ranges, complete-case accounting, target coding and scaling.
- The design matrix has full rank. Both regression fits used all 11,380 cases. Verified the mean fitted LPM probability equals the observed class share, and three fitted rows' dot products match predictions without publishing those rows.
- Ran the full technical master script in a fresh independent local folder with copies of the same original CSVs. Exit code 0. All 27 aggregate output files matched the original build byte-for-byte. Official internet re-download, public GitHub clone and GitHub publishing have not been tested in this environment.
- Compiled the LaTeX draft locally with pdfLaTeX after repairing missing format/font configuration; Overleaf compilation still required. Fresh copy run generated source fragments without local PDF compilation because the default local LaTeX setup lacked the format.
- Rendered and inspected draft slides / report figures. The HTML contains embedded aggregate JSON, no remote assets, and its JavaScript passed syntax checking. An actual interactive browser test was blocked by unavailable local Chromium binary; test the controls and online Pages yourself.
- The model specification was approved by the student. Student-authored hypotheses and interpretation are still outstanding.

## Updated draft — Dec 19
- Moved paper to top-level main.tex, separate sections and references.bib; figures, tables and numerical narrative facts are generated directly under replication/output.
- Reran the rearranged master script with the four original files and --models. All 27 aggregate output files were byte-identical to the earlier build; script finished successfully. Download script still not tested over the network.
- Compiled pdfLaTeX locally, ran BibTeX and repeated LaTeX passes until final 20-page PDF had no undefined citation/reference warnings or overfull boxes. Rendered the final pages as a contact sheet and inspected layout. All fourteen bibliography entries are cited (twelve scholarly papers plus two OECD sources); no undefined citation keys, unused bibliography entries, undefined references or unreferenced generated figures/tables.
- Literature summaries draw on abstracts, verified against opened publisher pages or alternate copies, not full article reading or student source verification.
- HTML embedded data contains 11,380 cases and the fitted models; JavaScript syntax checked successfully. Browser interaction and GitHub Pages not verified here.
- Report narrative values are generated from the aggregate CSVs by 08a_narrative_facts.py; method cutoffs are definitions, not results. The interactive suggested wording was checked against the same outputs.
- Presentation omitted per student update; no public repo, Overleaf upload, student-authored postmortem, pre-fit hypotheses or independent student review claimed.

## Student-edited project reconciliation — Dec 19
- Inspected the student's screenshot showing a successfully compiled 20-page Overleaf paper and the exported Overleaf source ZIP, which contained the student's revised conclusion and uploaded postmortem.
- Preserved those edits, added the approved affordable adult education and practical skills recommendation consistently, and inserted links to the actual repository URL provided by the student, expected GitHub Pages URL and final static PDF path.
- Recompiled revised source locally with pdfLaTeX and BibTeX to a 20-page PDF. Final log contained no undefined citation/reference or overfull-box warnings. Rendered the first, conclusion, and appendix pages and confirmed placement and readability. No missing or uncited citation keys.
- Compared all 27 aggregate output files against the prior verified build: no changes. Embedded HTML JSON matches 11,380 observations and models; JavaScript syntax passed. No raw or respondent-level data in the public archive.
- Final updated Overleaf compilation, repository file upload, public Pages deployment and signed-out link checks must be performed after delivery.
## Final publication verification — December 20, 2026

- Confirmed that the public GitHub Pages report loads successfully.
- Tested the interactive explorer using France and tertiary parental education.
- Verified that the selected filters returned 602 respondents, a mean earnings decile of 6.67, and a top-earner share of 36.2%.
- The displayed results matched the previously verified analytical outputs.
