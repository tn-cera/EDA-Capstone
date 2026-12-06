"""Consumer Lending Risk Insights — Data Cleaning
Student: Tanmay Navhade
PRN: 260840325076

Run: python data_cleaning.py
Keep the original CSV files in the same folder as this script.
Cleaned datasets are saved separately; original files are not modified.
"""
import pandas as pd
import numpy as np
from pathlib import Path

# 1. Load datasets
base_path = Path(__file__).resolve().parent
df = pd.read_csv(base_path / "credit_risk_applicants.csv")
prev = pd.read_csv(base_path / "credit_risk_previous_loans.csv")
print("Original shapes:", df.shape, prev.shape)

# 2. Select relevant features

keep_df = [
    "SK_ID_CURR",
    "TARGET",
    "CODE_GENDER",
    "DAYS_BIRTH",
    "NAME_EDUCATION_TYPE",
    "NAME_HOUSING_TYPE",
    "AMT_INCOME_TOTAL",
    "AMT_CREDIT",
    "AMT_ANNUITY",
    "DAYS_EMPLOYED",
    "OCCUPATION_TYPE",
    "EXT_SOURCE_1",
    "EXT_SOURCE_2",
    "EXT_SOURCE_3",
    "NAME_CONTRACT_TYPE",
    "NAME_INCOME_TYPE",
    "NAME_FAMILY_STATUS",
    "CNT_CHILDREN",
    "CNT_FAM_MEMBERS",
    "AMT_GOODS_PRICE",
    "FLAG_OWN_CAR",
    "FLAG_OWN_REALTY",
    "APARTMENTS_AVG",
    "YEARS_BUILD_AVG",
    "LIVINGAREA_AVG",
    "TOTALAREA_MODE",
    "EMERGENCYSTATE_MODE"
]

keep_prev = [
    "SK_ID_PREV",
    "SK_ID_CURR",
    "NAME_CONTRACT_STATUS",
    "AMT_CREDIT",
    "AMT_APPLICATION",
    "AMT_DOWN_PAYMENT",
    "CNT_PAYMENT",
    "NAME_CASH_LOAN_PURPOSE",
    "DAYS_DECISION",
    "NAME_CONTRACT_TYPE",
    "CODE_REJECT_REASON",
    "AMT_ANNUITY"
]

df = df[keep_df].copy()
prev = prev[keep_prev].copy()

# 3. Handle missing values in previous loan applications
# Retain missing financial terms where their meaning is uncertain.

prev.dropna(subset=["NAME_CONTRACT_STATUS"], inplace=True)

# 4. Handle missing values in current applicants

df["AMT_ANNUITY"] = df["AMT_ANNUITY"].fillna(
    df["AMT_ANNUITY"].median()
)

revolving = df[df["NAME_CONTRACT_TYPE"] == "Revolving loans"]

ratio = (revolving["AMT_GOODS_PRICE"] / revolving["AMT_CREDIT"]).median()

print(ratio)

df["AMT_GOODS_PRICE"] = df["AMT_GOODS_PRICE"].fillna(
    df["AMT_CREDIT"] * ratio
)

df["CNT_FAM_MEMBERS"] = df["CNT_FAM_MEMBERS"].fillna(
    df["CNT_FAM_MEMBERS"].mode()[0]
)

df["OCCUPATION_TYPE"] = df["OCCUPATION_TYPE"].fillna("Unknown")

df["EMERGENCYSTATE_MODE"] = df["EMERGENCYSTATE_MODE"].fillna("Unknown")

# 5. Handle upper-end outliers using IQR
# Preserve original amounts and create separate capped columns.

financial_cols = ["AMT_INCOME_TOTAL", "AMT_CREDIT",
                  "AMT_ANNUITY", "AMT_GOODS_PRICE"]

for col in financial_cols:

    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    upper = Q3 + 1.5 * IQR

    df[col + "_CAPPED"] = df[col].clip(upper=upper)

# 6. Correct anomalies and derive age and employment duration

df["DAYS_EMPLOYED"] = df["DAYS_EMPLOYED"].replace(365243, np.nan)

df["CODE_GENDER"] = df["CODE_GENDER"].replace("XNA", "Unknown")

df["AGE"] = (-df["DAYS_BIRTH"] / 365.25).round(2)

df["EMPLOYMENT_YEARS"] = (-df["DAYS_EMPLOYED"] / 365.25).round(2)

# 7. Validate cleaned datasets
print("Cleaned shapes:", df.shape, prev.shape)
print("Duplicate applicant IDs:", df["SK_ID_CURR"].duplicated().sum())
print("Duplicate previous loan IDs:", prev["SK_ID_PREV"].duplicated().sum())
print("Remaining employment sentinel values:", (df["DAYS_EMPLOYED"] == 365243).sum())
print("Applicant missing values:\n", df.isnull().sum())
print("Previous loan missing values:\n", prev.isnull().sum())

# 8. Save cleaned datasets without overwriting the originals
df.to_csv(base_path / "credit_risk_applicants_cleaned.csv", index=False)
prev.to_csv(base_path / "credit_risk_previous_loans_cleaned.csv", index=False)
print("Cleaning completed. Cleaned CSV files saved.")
