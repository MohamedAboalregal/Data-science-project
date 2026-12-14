# AI-Use Log (for Final Report Appendix)

All AI-assisted code cells in `cleaner_data.ipynb` are marked with `# AI-assisted`. Every line of code was reviewed by the team, executed from a clean kernel (`Restart Kernel and Run All`), and verified against the raw datasets and saved outputs.

| Tool | Task | What we changed | How we verified it |
| --- | --- | --- | --- |
| AI coding assistant (Qwen / Kimi / Claude / Antigravity) | Debugging data-cleaning functions, optimizing `KNNImputer` batching, and adding sensitivity checks | Added `requests` cache fallback for World Bank JSONs, simplified `TECH_TITLE` and `parse_title_salary`, added `seniority_rank` and batched transforms to `KNNImputer`, added currency/remote sensitivity checks, and added axis units on all 7 figures | Executed all 32 notebook cells with `0` cell errors, inspected random title samples, and verified all counts and CSVs in `data/processed/` |
| AI language & structure check | Proofreading formatting, checking guideline checklist alignment, and organizing tables | Replaced stale hard-coded Markdown figures with dynamic code prints, expanded `ethics_audit.csv` with exact counts, and aligned `README.md` with CC BY-NC 4.0 / CC BY 4.0 licences | Team verified every metric against printed notebook outputs and rewrote all report narrative explanations in our own words |
| Final data-quality and evidence review | Reconcile the annual-pay row flow and review ethics and interpretation | Added dynamic counts for missing country/FX/World Bank inputs, audited salary disclosure under keep-most-complete deduplication, documented the 73.5% English-only tech-title filter, and revised report claims and team cell assignments | Re-ran all 32 notebook cells (7 figures, 0 cell errors); checked the generated audit tables and final report and study guide |

No synthetic or sample rows were generated or substituted. All results come directly from the raw files in `data/raw/`.

