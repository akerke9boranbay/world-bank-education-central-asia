# Income, gender and secondary school participation in Central Asia
**Independent learning portfolio | Akerke Boranbay | December 2026**

## Executive summary

This exploratory study combines UNESCO UIS secondary gross enrolment indicators and World Bank national accounts GDP per capita in five Central Asian economies over 2000–2025. It asks whether aggregate income is associated with participation in secondary education, after accounting for persistent country differences and common time shocks, and describes gender differences on comparable reporting years.

All five countries have comparable observations in 2024. Kazakhstan reported a total ratio of 97.20%, Tajikistan 86.90%, a spread of 10.30 percentage points (pp). Tajikistan's reported female ratio was 8.05 pp below the male ratio.

The pooled income association is positive: 0.43 pp higher enrolment per 10% higher real GDP per capita. Controlling for country and year effects reduces the estimated association to 0.10 pp (illustrative 95% interval −1.68 to +1.88 pp). First differences yield a similarly small point estimate. The results are sensitive to country exclusions and do not support a causal or decisive policy claim.

## 1. Motivation and questions

Secondary education is relevant to SDG 4: inclusive and equitable education. Aggregate national income can reflect resources for education, but also changing demographics, institutions and economic structure. A raw association may therefore be misleading.

- How has secondary gross enrolment changed within countries?
- Where do female and male ratios differ in the latest common year?
- Does the pooled cross-country income relationship persist after adjusting for stable country characteristics and common annual factors?
- How sensitive is that relationship to alternative models and the sample?

## 2. Data and quality

**Sources:** World Bank World Development Indicators (WDI); UNESCO Institute for Statistics for enrolment; World Bank/OECD national accounts for real GDP per capita. Snapshot vintage: December 2026. WDI metadata last updated 16 December 2026.

| Indicator | WDI code | Unit |
|---|---|---|
| Secondary school enrolment, total | SE.SEC.ENRR | Gross ratio, % |
| Secondary school enrolment, female | SE.SEC.ENRR.FE | Gross ratio, % |
| Secondary school enrolment, male | SE.SEC.ENRR.MA | Gross ratio, % |
| Real GDP per capita | NY.GDP.PCAP.KD | Constant 2015 US dollars |

The five countries are Kazakhstan (KAZ), Kyrgyz Republic (KGZ), Tajikistan (TJK), Turkmenistan (TKM) and Uzbekistan (UZB). The initial balanced grid has 130 country-years (5 × 26); total enrolment is available for 92 (70.8%), whereas GDP is available for all 130. Each country-year receives equal weight; this is not a population-weighted regional estimate.

| Country | Complete country-years | Out of 26 |
|---|---:|---:|
| Kazakhstan | 18 | 69.2% |
| Kyrgyz Republic | 25 | 96.2% |
| Tajikistan | 19 | 73.1% |
| Turkmenistan | 7 | 26.9% |
| Uzbekistan | 23 | 88.5% |

We retain observations with missing values in the raw data and use complete cases for regression. No zero imputation or interpolation is used. Data checks validate unique keys, the 130-cell grid, positive GDP, and nonnegative gross enrolment. Gross ratios can exceed 100% because pupils outside the official school-age range can be enrolled. Missingness may be informative; the model sample is unbalanced.

![Data completeness and raw income relationship](panel_coverage_income.png)

## 3. Descriptive analysis

The 2024 same-year comparison is preferable to using latest values from different years. The total ratios were 97.20% (KAZ), 91.34% (KGZ), 86.90% (TJK), 94.65% (TKM), and 96.84% (UZB). The female-minus-male gaps were −0.89, +2.30, −8.05, +0.18 and −0.67 pp respectively.

![Total enrolment over time](enrolment_trends.png)

Available-period linear slopes (descriptive pp per calendar year) are +0.02 in Kazakhstan, +0.37 in Kyrgyz Republic, +0.67 in Tajikistan, +2.23 in Turkmenistan and +0.06 in Uzbekistan. Turkmenistan's slope uses only 2019–2025, whereas other countries use different available windows. These slopes are not comparable long-run growth rates or forecasts.

![Female minus male ratio](gender_gap.png)

## 4. Statistical methods

Let y_it be total gross enrolment in country i and year t; x_it = ln(real GDP per capita). The main specification is:

**y_it = alpha_i + lambda_t + beta x_it + epsilon_it**

Country fixed effects (alpha_i) absorb stable country characteristics. Year fixed effects (lambda_t) absorb common yearly differences. Beta measures a conditional association; beta × ln(1.10) is the fitted difference in gross enrolment (percentage points) for a 10% higher GDP per capita.

We compare pooled OLS, one-way country fixed effects, and two-way country and year fixed effects on the same 92 complete cases. For robustness, we estimate a model in consecutive annual differences with year effects (83 observations), restrict two-way FE to 2010–2024, and re-estimate two-way FE after excluding each country.

OLS coefficients are obtained via least squares; the design matrix is checked for full rank. Standard errors use the CR1 country-clustered sandwich covariance with the G/(G−1) × (n−1)/(n−k) small-sample adjustment and t critical values with G−1 degrees of freedom. This allows within-country residual dependence in principle but five country clusters are too few for trustworthy nominal coverage. Intervals are reported as illustrative only; no hypothesis-test significance claims are made. The R-squared is overall in-sample fit including fixed effects, not predictive performance.

## 5. Results and robustness

All estimates below are in percentage points for a 10% increase in GDP per capita (or annual GDP change in the differenced specification).

| Specification | n | Estimate (pp) | Illustrative 95% interval |
|---|---:|---:|---:|
| Pooled OLS | 92 | +0.43 | [0.18, 0.67] |
| Country FE | 92 | +0.69 | [−0.40, 1.78] |
| Country + year FE | 92 | +0.10 | [−1.68, 1.88] |
| First differences + year FE | 83 | +0.03 | [−2.63, 2.70] |
| Two-way FE, 2010–2024 | 60 | +0.12 | [−2.63, 2.87] |

The positive pooled association attenuates substantially after common annual factors are included. The one-way estimate is larger than the pooled estimate, indicating that neither between-country differences nor time variation should be ignored. The first-difference and restricted-window models produce small estimates with wide illustrative intervals.

Leave-one-country-out estimates range from −0.31 pp when excluding Kazakhstan to +1.29 pp when excluding Uzbekistan. The sign changes when Kazakhstan or Tajikistan is excluded. The central finding is therefore **model dependence and uncertainty**, not proof that income has no effect.

![Model comparison and country exclusion](model_sensitivity.png)

The two-way model's in-sample RMSE is 2.82 pp, and its overall R-squared is 0.775. The residual plots show dispersion and sizeable country-year deviations, including a prominent Turkmenistan observation. Residuals over time suggest possible country-specific dynamics; no assumption of independent annual observations is made. In-sample fit is not evidence of good out-of-sample prediction.

![Residual diagnostic plots](model_diagnostics.png)

## 6. Policy implications and limitations

1. **Investigate participation barriers, not merely income.** The large observed gender difference in Tajikistan warrants further disaggregated descriptive research using completion, net enrolment, household income and rural/urban measures; this study does not diagnose the causes.
2. **Improve comparable reporting.** Prioritise consistent annual reporting and document breaks in series, especially where missingness is substantial.
3. **Avoid attributing outcomes to GDP alone.** A credible impact evaluation would need a defined policy intervention, a defensible identification strategy, pre-intervention checks where applicable, and more granular evidence.
4. **Treat gross ratios as capacity/participation proxies.** They do not directly measure net attendance, completion, learning outcomes, educational quality, or individual inequality.

This is a small observational, regional panel. Time-varying confounders, reverse causality, measurement differences, common shocks with heterogeneous effects, and nonrandom missingness remain possible. Five clusters preclude reliable conventional cluster-based inference. Fixed effects do not solve these limitations. GDP in constant USD measures real output and is not a PPP-adjusted measure of cross-country living standards.

## 7. Reproducibility and sources

Run `python analysis.py`, `python panel_analysis.py`, then `python validate_results.py` using the pinned requirements. The fixed snapshots allow offline replication. Source files and derived outputs are separated. The validation checks the main two-way FE coefficient independently using residualisation (Frisch–Waugh–Lovell), sample sizes, country-year coverage, and published results. Refreshing the data may change results; this report describes the committed December 2026 snapshot.

- [World Bank WDI — secondary gross enrolment](https://data.worldbank.org/indicator/SE.SEC.ENRR), [female](https://data.worldbank.org/indicator/SE.SEC.ENRR.FE), [male](https://data.worldbank.org/indicator/SE.SEC.ENRR.MA).
- [World Bank WDI — GDP per capita (constant 2015 US$)](https://data.worldbank.org/indicator/NY.GDP.PCAP.KD).
- [WDI enrolment metadata and limitations](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SE.SEC.ENRR).
- [GDP per capita metadata](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/NY.GDP.PCAP.KD).
- Cameron, A. C., & Miller, D. L. (2015). A Practitioner's Guide to Cluster-Robust Inference. *Journal of Human Resources*, 50(2), 317–372. [Author manuscript](https://www.econ.ucdavis.edu/faculty/cameron/research/Cameron_Miller_JHR_2014_July_09.pdf).

Data source attribution: The World Bank: World Development Indicators: UNESCO UIS and national accounts data providers. Data have been transformed for analysis; see [World Bank dataset terms](https://data.worldbank.org/summary-terms-of-use). No institutional endorsement is implied. Developed with AI assistance as a learning portfolio, not an official or commissioned World Bank study.
