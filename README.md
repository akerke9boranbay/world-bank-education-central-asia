# Secondary school enrolment in Central Asia
### Enrolment, gender gaps and economic development | World Development Indicators, 2000–2025

This independent portfolio project explores secondary education participation in Kazakhstan and its Central Asian neighbours. It connects education research with statistical analysis and international development.

**Updated: panel regression and robustness analysis.** Read the [research report](RESEARCH_REPORT.md) for methodology, model interpretation and policy implications.

## Research questions

1. How have gross secondary enrolment ratios evolved across Kazakhstan, Kyrgyz Republic, Tajikistan, Turkmenistan and Uzbekistan?
2. How large is the difference between countries in the latest year with data for all five?
3. How does female enrolment compare with male enrolment in that same-year comparison?
4. Does the association with real GDP per capita persist with country and year fixed effects?

## Main findings

The latest year with complete total and sex-specific observations for all five countries is **2024**.

| Country | Total gross enrolment (%) | Female (%) | Male (%) | Female − male (pp) |
|---|---:|---:|---:|---:|
| Kazakhstan | 97.20 | 96.74 | 97.63 | −0.89 |
| Kyrgyz Republic | 91.34 | 92.52 | 90.23 | +2.30 |
| Tajikistan | 86.90 | 82.89 | 90.95 | −8.05 |
| Turkmenistan | 94.65 | 94.74 | 94.56 | +0.18 |
| Uzbekistan | 96.84 | 96.49 | 97.17 | −0.67 |

- Kazakhstan had the highest reported total ratio among these five countries in 2024, and Tajikistan the lowest. The difference was **10.30 percentage points**.
- Tajikistan had the largest absolute gender difference (8.05 percentage points, with a lower female ratio).
- Kyrgyz Republic had a higher female than male ratio; Kazakhstan, Uzbekistan and Turkmenistan were within one percentage point of parity.
- 2025 observations are available for four countries, but Tajikistan's latest total is 2024. Comparing all five in 2024 avoids mixing reporting years.

These findings are descriptive. They are not causal estimates or claims about individual school attendance.

## Income and enrolment: panel regression

The extended analysis joins [real GDP per capita (constant 2015 US$)](https://data.worldbank.org/indicator/NY.GDP.PCAP.KD) to the enrolment data. There are 92 complete country-year observations of 130 possible. A pooled regression estimates +0.43 percentage points per 10% higher real GDP per capita; after country and year fixed effects the estimate is +0.10 pp. The first-difference estimate is +0.03 pp.

| Model | N | Estimated pp per 10% GDP change | Illustrative 95% interval |
|---|---:|---:|---:|
| Pooled OLS | 92 | +0.43 | [0.18, 0.67] |
| Country FE | 92 | +0.69 | [−0.40, 1.78] |
| Country + year FE | 92 | +0.10 | [−1.68, 1.88] |
| First differences + year FE | 83 | +0.03 | [−2.63, 2.70] |
| Two-way FE, 2010–2024 | 60 | +0.12 | [−2.63, 2.87] |

![Model estimates and leave-one-country-out sensitivity](model_sensitivity.png)

**Conclusion:** the pooled positive association is not robust to time controls and country exclusions. This is an exploratory association—not a causal effect or prediction. With only five clusters, conventional country-clustered confidence intervals are illustrative rather than reliable formal inference. The [research report](RESEARCH_REPORT.md) explains this and provides policy questions rather than unsupported prescriptions.

![Data coverage and income scatterplot](panel_coverage_income.png)

## Visualisations

![Gross secondary school enrolment trends](enrolment_trends.png)

![Male–female enrolment gap in 2024](gender_gap.png)

## Data and methods

Source: **The World Bank: World Development Indicators: UNESCO Institute for Statistics (UIS)**.
API metadata last updated 16 December 2026; snapshot retrieved December 2026.

- [Total gross secondary school enrolment](https://data.worldbank.org/indicator/SE.SEC.ENRR) — SE.SEC.ENRR
- [Female gross secondary school enrolment](https://data.worldbank.org/indicator/SE.SEC.ENRR.FE) — SE.SEC.ENRR.FE
- [Male gross secondary school enrolment](https://data.worldbank.org/indicator/SE.SEC.ENRR.MA) — SE.SEC.ENRR.MA

The gross enrolment ratio measures enrolled pupils of any age relative to the population of the official secondary-school age group. It can be above 100%. The gender gap is the female ratio minus the male ratio (percentage points); the gender parity ratio is female divided by male.

The dataset has 390 possible country-year-indicator observations (five countries × 26 years × three indicators). Of these, 270 have a reported value; 120 are missing. The analysis keeps missing values rather than imputing zeros or interpolating them. Lines break at unavailable observations. The common-year analysis makes cross-country comparisons for one reporting year.

## Reproduce the analysis

Python 3.10+:

```bash
python -m pip install -r requirements.txt
python analysis.py
python panel_analysis.py
python validate_results.py
```

The committed CSV is a reproducible data snapshot. To retrieve a fresh snapshot from the official API (requires internet; values may be revised):

```bash
python analysis.py --refresh
python panel_analysis.py --refresh
```

| File | Purpose |
|---|---|
| education_data.csv | API observations in tidy format, including missing records |
| analysis.py | Data checks, descriptive statistics, derived indicators and graphics |
| country_year_summary.csv | Country-year table with gaps and parity ratios |
| enrolment_trends.png | Annual total enrolment trends |
| gender_gap.png | Same-year sex-specific differences |
| requirements.txt | Pinned Python dependencies |
| gdp_data.csv | Archived real GDP per capita API observations |
| panel_analysis.py | Fixed-effects regressions, sensitivity, coverage and diagnostics |
| panel_data.csv / panel_coverage.csv | Joined panel and missingness summary |
| model_results.csv / leave_one_country_out.csv | Estimates and sample sensitivity |
| model_diagnostics.csv / trend_slopes.csv | Residuals and descriptive trend slopes |
| panel_coverage_income.png / model_sensitivity.png / model_diagnostics.png | Model and data figures |
| validate_results.py | Independent regression coefficient and data checks |
| RESEARCH_REPORT.md | Full research brief with methods, interpretation and limitations |

## Limitations and interpretation

Gross enrolment is not the same as net enrolment, completion, attendance, quality of education or the percentage of school-age children enrolled. Country data coverage varies substantially (especially Turkmenistan); trends with missing years should be interpreted cautiously. Indicators may be revised. Country-level gender differences do not identify individual-level inequality or the reasons behind it. No causal conclusions are drawn. Further work could incorporate completion rates, income, rural/urban differences and comparable microdata.

Data use: CC BY 4.0 where indicated in the source metadata, subject to [World Bank dataset terms](https://data.worldbank.org/summary-terms-of-use). Data have been reshaped and visualised in this project. This is an independent educational portfolio project and is not affiliated with or endorsed by the World Bank.

**Portfolio owner:** Akerke Boranbay | [LinkedIn](https://www.linkedin.com/in/akerke-boranbay-40b074458/). Project developed with AI assistance as a learning exercise; the analysis should be reviewed and understood before being presented in interviews.
