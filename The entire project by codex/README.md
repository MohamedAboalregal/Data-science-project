# CS414 Track 6: Tech Job Market and Economy

## Research question

Among job postings with disclosed compensation, how do annualized salaries adjusted for purchasing power differ across countries, seniority levels, and named technical skills?

The analysis is descriptive. It uses reported or conservatively regex-recovered pay for the main findings and presents imputation separately as a sensitivity analysis.

## Data sources and provenance

1. **Job postings with text and extracted labels** — Alion's 8,000-posting job-posting-extraction dataset. The saved source is `data/raw/job_postings_raw.parquet`. The labels are expanded to one posting-country row before merging.
   - Repository: https://huggingface.co/datasets/alion-io/job-posting-extraction
   - Alion data catalogue: https://alion.io/data
   - Hugging Face metadata identifies the repository as gated and lists its license as `other`. The team confirmed academic-use permission for this project. Do not redistribute the raw postings beyond the approved course submission.

2. **World Bank baseline indicators** — `data/raw/world_bank_raw.csv` contains GDP per capita (current US$), GDP growth, and unemployment values gathered for the original project.

3. **World Bank PPP and exchange-rate indicators** — raw JSON responses are saved in `data/raw/*_response.json`. The notebook uses the latest available value per economy for:
   - `NY.GDP.PCAP.PP.CD`: GDP per capita, PPP (current international $)
   - `PA.NUS.PPP`: GDP PPP conversion factor (local currency units per international $)
   - `PA.NUS.FCRF`: official exchange rate (local currency units per US$)

   World Bank API guide: https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api-documentation. The response payloads record a last-updated date of 2026-11-11. The World Bank's default dataset license is CC BY 4.0; credit the World Bank and indicate modifications: https://datacatalog.worldbank.org/public-licenses.

## Methods

- The two original sources are flattened and merged by country code. PPP indicators are added through a second country-code merge.
- Salary bounds are standardized, invalid or reversed values are marked missing, and text ranges are recovered only when the salary context, currency, and pay period are clear.
- Monthly, weekly, daily, and hourly values are annualized using factors 12, 52, 260 working days, and 2,080 working hours.
- Salary currencies are converted to the hiring country's local currency, then to current international dollars using the GDP PPP conversion factor.
- Outliers are flagged using a 3-IQR rule on log salary and retained. Country comparisons use a median and require at least eight observed salary rows.
- Median, country-by-seniority, and KNN imputations are compared with five-fold group validation by posting ID. The primary findings use observed salaries only.

## Reproducing the analysis

Run from this project folder with Python 3.14.7:

```powershell
py -3.14 -m pip install -r requirements.txt
py -3.14 -m jupyter lab notebook.ipynb
```

Open `notebook.ipynb` and choose **Restart Kernel and Run All Cells**. It uses relative paths and the included data. World Bank responses are cached locally, so a normal rerun does not make API requests. If a response file is removed, the notebook makes a single batch request for that indicator and caches it. No Hugging Face login is needed for this analysis notebook.

`data_collection.ipynb` preserves the original collection cells at the beginning and includes the completed Track 6 continuation. The standalone `notebook.ipynb` is the clean, offline-runnable analysis notebook for submission.

## Outputs

- `data/processed/track6_cleaned_postings.parquet`: cleaned posting-country records with salary and imputation columns.
- `results/`: before/after audits, country and seniority summaries, skill counts, imputation scores, and ethics checks.
- `results/figures/`: eight labeled PNG figures for the report and presentation.

## Results at a glance

- The source has 8,000 unique postings, expanded to 8,072 posting-country rows; 72 postings list more than one country.
- The conservative text regex recovered 51 salary ranges. A total of 2,327 rows have usable annual PPP salaries (28.83% of posting-country rows).
- Among 21 countries with at least eight disclosed salary rows, country median salary PPP and GDP per capita PPP have Spearman rho = 0.4675 (two-sided p = 0.03259).
- The country-by-seniority median had the lowest five-fold log10 RMSE (0.24691), compared with KNN (0.25584) and a global median (0.30034).
- Seniority medians rise from about 46,280 international $ for interns to about 150,434 for staff in this sample. This group difference is descriptive and mixes countries and job families.

These figures describe this dataset only. Salary disclosure is selective, most postings do not have usable pay, job-country rows may repeat a posting, and the World Bank reference years do not match posting dates.

## Team completion

The course guidelines prohibit submitting AI-written report text as a student's own work. `REPORT_TEMPLATE.md` is a blank structure for the team to complete in its own words. Add a team-written 8–10 page report PDF, each member's contribution note, and the individual confidential peer evaluations before treating this folder as the final submission. A reviewed 9-slide presentation is prepared in the live Spaces canvas; replace its team/presenter placeholders and rehearse the 12-minute talk and 7-minute Q&A. `PRESENTATION_OUTLINE.md` matches that deck.
