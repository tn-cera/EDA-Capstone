# Consumer Lending Risk Insights Through Data-Driven Analytics

> An exploratory and statistical assessment of repayment difficulties, designed to support better lending decisions.

![Python](https://img.shields.io/badge/Python-3.x-3776AB)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458)
![SciPy](https://img.shields.io/badge/SciPy-Statistics-8CAAE6)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626)

## Business problem

A consumer lender faces two competing risks: approving loans that may lead to repayment difficulties and rejecting customers who could repay. This project investigates financial characteristics, customer profiles and previous loan applications to identify useful risk signals and recommend evidence-based lending practices.

## Portfolio at a glance

| Metric | Value |
|---|---:|
| Current applicants | 307,511 |
| Previous loan applications | 1,670,214 |
| Applicants with payment difficulties | 24,825 |
| Applicants without defined payment difficulties | 282,686 |
| Observed payment difficulty rate | 8.07% |

`TARGET = 1` represents payment difficulties; `TARGET = 0` represents no defined payment difficulties. The term *default rate* is used as shorthand for the observed target proportion.

## Data and methodology

| Dataset | Original dimensions | Purpose |
|---|---|---|
| `credit_risk_applicants.csv` | 307,511 × 122 | Current applicant and financial information |
| `credit_risk_previous_loans.csv` | 1,670,214 × 37 | Historical applications and outcomes |
| `credit_risk_metadata.csv` | 160 × 5 | Variable definitions |

Current and previous applications are linked using `SK_ID_CURR`. Historical rejection information is evaluated at applicant level to avoid counting the same applicant multiple times.

```mermaid
flowchart LR
    A[Raw datasets] --> B[Data preparation]
    B --> C[Exploratory analysis]
    C --> D[Statistical testing]
    D --> E[Credit policy recommendations]
```

Data preparation includes business-driven feature selection, missing-value treatment, IQR-based outlier handling and anomaly detection. Original financial values are preserved for primary analysis, with capped copies used for visualization. The employment sentinel value `365243` is treated as missing rather than a genuine employment duration.

The exploratory analysis covers univariate distributions, bivariate comparisons, multivariate risk patterns and Pearson correlation.

## Key findings

| Finding | Business implication |
|---|---|
| Income alone does not establish repayment risk (p = 0.2325). | Evaluate income together with borrowing obligations and credit information. |
| Previous refusal: 10.32% default rate versus 7.07% without refusal among applicants with prior history. | Investigate previous rejection reasons rather than automatically rejecting applicants. |
| Low income with medium credit has a 10.13% default rate, compared with 5.37% for very high income with very high credit. | Assess income and loan amount jointly; larger loans are not necessarily riskier. |
| External scores are lower on average among applicants with payment difficulties. EXT_SOURCE_3 has a target correlation of −0.179. | Use available scores as supporting evidence, not standalone approval rules. |
| Low-skill laborers show a 17.15% observed rate. | Verify individual income stability rather than reject based on occupation. |

### Previous rejection and current repayment risk

| Previous application history | Observed default rate | Applicants |
|---|---:|---:|
| No previous refusal | 7.07% | 190,763 |
| At least one previous refusal | 10.32% | 100,294 |

The difference is 3.25 percentage points. Most previously refused applicants did not experience current payment difficulties, so rejection history should trigger review rather than automatic exclusion.

## Statistical evidence

All tests use a 5% significance level.

| Hypothesis | Test | Statistic | P-value | Decision |
|---|---|---:|---:|---|
| Defaulters have lower mean income | Welch two-sample t-test | −0.731 | 0.2325 | Fail to reject H0 |
| Default rates differ across genders | Two-proportion Z-test | 30.339 | 3.55e-202 | Reject H0 |
| Education and default are associated | Chi-square test | 1019.21 | 2.45e-219 | Reject H0 |
| Previous refusal is associated with higher default | Two-proportion Z-test | 30.369 | 7.10e-203 | Reject H0 |
| Default rate exceeds assumed 5% reference | One-proportion Z-test | 78.186 | <0.001 | Reject H0 |

The 5% reference is an academic assumption, not a verified industry benchmark. Statistical association does not establish causality or justify demographic-based lending decisions.

## Recommended credit policy

- **Loan approval:** assess affordability, credit information and application history together.
- **Customer profiling:** use financial uncertainty and risk indicators to guide additional review.
- **Interest rates:** assess repayment capacity before changing rates, loan amounts or terms.
- **Documentation:** request supporting evidence when financial information is incomplete.
- **Employment verification:** verify income regularity and accept appropriate alternative income evidence.

These are proposed policies, not validated automated lending rules.

## Project deliverables

| Artifact | Purpose |
|---|---|
| `Credit_Risk_EDA_Refined.ipynb` | End-to-end analysis and statistical testing |
| `data_cleaning.py` | Standalone data preparation script |
| `Credit_Risk_Report_Revised.pdf` | Detailed analytical report |
| [Credit_Risk_Presentation.pptx](Credit_Risk_Presentation.pptx) | Presentation of findings and recommendations |

## Getting started

Install the required Python libraries:

```bash
pip install pandas numpy matplotlib seaborn scipy statsmodels jupyter
```

Place the original CSV files alongside `data_cleaning.py` and run:

```bash
python data_cleaning.py
```

Open the analysis notebook in Jupyter and adjust its dataset paths to your local environment before running all cells.

## Limitations

Missing external scores and housing information reduce coverage. Extreme incomes may influence mean-based tests. Historical refusal does not establish past repayment failure. The findings are observational, and proposed credit policies require further validation before implementation. Reported results are based on the original executed notebook; the refined version should be rerun to confirm reproducibility.

## Author

**Tanmay Navhade**  
PGCP – Big Data Analytics | C-DAC  
Exploratory Data Analysis – End Module Project
