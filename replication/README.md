# Replication: five steps
1. Unzip the project and install Python 3.12. Open Terminal in the root project directory.
2. Run `python -m pip install -r requirements.txt`.
3. Run `python replication/code/01_download.py` to download the four official files, or put the same four original CSVs under replication/data/raw (canonical names: prgfrap1.csv, prgespp1.csv, prgdeup1.csv, prgusap1_2012.csv). Compare SHA-256 hashes with replication/output/tables/file_facts.csv.
4. Run `python replication/code/run_all.py --models`. This rebuilds all descriptive and model outputs, embedded interactive data and generated LaTeX fragments. Use --download if you want the master script to download first.
5. Open docs/index.html in a browser. Upload the combined project ZIP to Overleaf; confirm main.tex and pdfLaTeX. Recompile. Locally, run pdflatex main, bibtex main, pdflatex main twice if full LaTeX is installed.

Software: Python 3.12, pandas 2.2.3, numpy 2.3.5, matplotlib 3.10.8. All aggregation and regression are deterministic. No split or stochastic model was requested; full data are fitted. Estimated runtime under one minute with local CSVs; network download time varies.

| Script | Reads | Writes | Purpose |
|---|---|---|---|
| 01_download.py | Official OECD CSV URLs | data/raw/*.csv | Download official untouched data |
| 02_prepare.py | data/raw | data/processed, output/tables | Audit, clean, account for exclusions and derive harmonized variables |
| 03_validate.py | processed data, accounting | console | Verify counts, codes, ranges and groups |
| 04_explore.py | processed data | output/tables | EDA and aggregated HTML inputs |
| 05_figures.py | output/tables and processed | output/figures | Seven exploratory figures |
| 06_models.py | processed data | output/tables, output/figures | OLS and LPM, diagnostics and scenarios |
| 07_embed_html.py | page_data.json | ../docs/index.html | Embed aggregate JSON into standalone HTML |
| 08_report.py, 08a_narrative_facts.py | aggregate CSV tables | output/latex | Generate paper tables, coefficients, equations and numeric macros |
| run_all.py | files above | all derived outputs | Master script in order |

Data provenance and license notes in ../documentation/data_provenance.md. Public-use data are obtainable from https://www.oecd.org/en/data/datasets/piaac-1st-cycle-database.html. No respondent-level data are distributed here; verify official terms and hashes and keep the data private. All paper figures and tables are saved in output.
