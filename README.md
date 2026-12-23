# Secondary school enrolment in Central Asia
### An exploratory analysis using World Development Indicators, 2000–2025

This independent portfolio project explores secondary education participation in Kazakhstan and its Central Asian neighbours. It connects education research with statistical analysis and international development.

## Research questions

1. How have gross secondary enrolment ratios evolved across Kazakhstan, Kyrgyz Republic, Tajikistan, Turkmenistan and Uzbekistan?
2. How large is the difference between countries in the latest year with data for all five?
3. How does female enrolment compare with male enrolment in that same-year comparison?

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
```

The committed CSV is a reproducible data snapshot. To retrieve a fresh snapshot from the official API (requires internet; values may be revised):

```bash
python analysis.py --refresh
```

| File | Purpose |
|---|---|
| education_data.csv | API observations in tidy format, including missing records |
| analysis.py | Data checks, descriptive statistics, derived indicators and graphics |
| country_year_summary.csv | Country-year table with gaps and parity ratios |
| enrolment_trends.png | Annual total enrolment trends |
| gender_gap.png | Same-year sex-specific differences |
| requirements.txt | Python dependencies |

## Limitations and interpretation

Gross enrolment is not the same as net enrolment, completion, attendance, quality of education or the percentage of school-age children enrolled. Country data coverage varies substantially (especially Turkmenistan); trends with missing years should be interpreted cautiously. Indicators may be revised. Country-level gender differences do not identify individual-level inequality or the reasons behind it. No causal conclusions are drawn. Further work could incorporate completion rates, income, rural/urban differences and comparable microdata.

Data use: CC BY 4.0 where indicated in the source metadata, subject to [World Bank dataset terms](https://data.worldbank.org/summary-terms-of-use). Data have been reshaped and visualised in this project. This is an independent educational portfolio project and is not affiliated with or endorsed by the World Bank.

**Portfolio owner:** Akerke Boranbay | [LinkedIn](https://www.linkedin.com/in/akerke-boranbay-40b074458/). Project developed with AI assistance as a learning exercise; the analysis should be reviewed and understood before being presented in interviews.
