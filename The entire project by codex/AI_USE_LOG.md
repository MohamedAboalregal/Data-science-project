# AI Use Log

## Task 1 - 2026-12-12 (Initial Check)
- **Tool:** VS Code Copilot coding agent, Python 3.14.7, pip.
- **Task:** Check Task 1 prerequisites and verify saved raw/integrated data files.
- **What changed:** Added initial log entry; no notebook or raw data files were modified.
- **What was verified:** Confirmed `job_postings_raw.parquet` (8,000 rows, 7 columns), `world_bank_raw.csv` (263 rows, 9 columns), and `integrated_dataset.parquet` (8,072 rows, 34 columns).

## Task 2 - 2026-12-12 (Full Reproducible Analysis Pipeline)
- **Tool:** Antigravity AI coding assistant, Python 3.14.7 (`pandas`, `numpy`, `scipy`, `scikit-learn`, `missingno`, `matplotlib`, `seaborn`, `sqlite3`, `nbformat`, `nbconvert`).
- **Task:** Build the end-to-end CS414 pipeline in `notebook.ipynb`, cache the exchange-rate API response (`data/raw/exchange_rates_usd.json`), write `README.md` and `requirements.txt`, and execute the full notebook on the real datasets.
- **What changed:**
  - Left `data_collection.ipynb`, `data/raw/job_postings_raw.parquet`, and `data/raw/world_bank_raw.csv` untouched.
  - Created `notebook.ipynb` (39 cells, every AI-assisted code cell marked `# AI-assisted`), covering: provenance & offline-first loading, batch FX API caching, World Bank aggregate filtering (preserving `NA` Namibia and `ZA`/`ZM`/`ZW`/`XK`), before/after data-audit tables, dtype/string/duplicate/date/regex cleaning, targeted parser-error outlier filtering, `missingno` missingness plots, 5-way imputation comparison (`Deletion`, `SimpleImputer` mean/median, `Group Median` by seniority, `KNNImputer`) with 20% grouped holdout validation (`SEED = 42`), SQLite warehouse export (`data/processed/project_warehouse.db`), statistical hypothesis tests (`spearmanr`, `kruskal`, `linregress`, `chi2_contingency`), 8 charts, and dataset-specific ethical evaluation naming exact columns, groups, and team decisions.
  - Created `README.md` and pinned `requirements.txt`.
- **What was verified:**
  - Executed `notebook.ipynb` top-to-bottom from a clean kernel via `py -m jupyter nbconvert --to notebook --execute --inplace notebook.ipynb` (exit code 0, zero cell errors).
  - Checked real outputs: H1 Spearman $\rho = 0.732$ ($p = 0.000241$) across 20 countries ($n \ge 10$); H2 seniority Kruskal-Wallis $H = 354.77$ ($p = 1.46 \times 10^{-73}$); KNNImputer holdout `RMSE_log10 = 0.2486`, `R² = 0.6163`.
  - Visually inspected generated charts (`missingno`, imputation KDE/boxplots, H1 log-log scatter, Spearman heatmap & disclosure rate bar chart).
  - Note for team: rewrite all printed insight takeaways in your own words inside the final 8–10 page `report.pdf` and verify oral understanding of every cell before submission.


## Task 3 — 2026-12-12 (CS414 Track 6 completion)
- **Tool:** OpenAI ChatGPT/Codex and the project's Python 3.14.7 environment.
- **Task:** Complete the saved-data analysis for Track 6 (tech job market and economy).
- **What changed:** Preserved the original data-collection cells 0–28 in data_collection.ipynb and replaced its existing continuation with the Track 6 analysis. Added a standalone offline-runnable notebook.ipynb, three cached World Bank API response files, requirements.txt, project documentation, cleaned data, result tables, and figures. AI-assisted notebook code cells are marked with comments.
- **What was verified:** Ran all 32 cells in notebook.ipynb from a fresh kernel against the supplied local files. It rebuilt the 8,072 posting-country rows from 8,000 postings, recovered 51 text salary ranges, converted 2,327 salaries to annual PPP units, and generated the reported tables and charts without errors. World Bank responses were already cached for the run.
- **Human input:** The team confirmed academic-use permission for the gated Alion dataset. Team members should independently verify and be able to explain every submitted code cell and finding.

### Superseding clarification
The earlier Task 2 entry in this log records a previous analysis version and its results. The current `notebook.ipynb`, `data_collection.ipynb` continuation, result tables, and figures are the Track 6 version described in the Task 3 entry above; use their saved outputs and the current README values. The earlier H1 and holdout metrics are not findings in this submission.
