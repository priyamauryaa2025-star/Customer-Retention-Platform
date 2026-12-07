# Dataset Documentation

## 1. Project Title
AI-Powered Customer Intelligence and Retention Platform

## 2. Dataset Overview
The project uses the Telco Customer Churn dataset to analyse customer behaviour and predict customer churn.

The dataset contains information about customer demographics, subscribed services, account details, contract types, payment methods, and churn status.

## 3. Dataset Source
Dataset: Telco Customer Churn Dataset (IBM sample dataset).

Original file:
`data/raw/Telco-Customer-Churn.csv`

Cleaned file:
`data/processed/telco_customer_churn_cleaned.csv`

## 4. Dataset Description

| Attribute | Description |
|---|---|
| Total records | 7,043 |
| Original columns | 21 |
| Target variable | Churn |
| Customer identifier | customerID |
| Numerical features | 4 |
| Categorical features | 15 |

## 5. Important Dataset Features

### Customer Demographics
- gender
- SeniorCitizen
- Partner
- Dependents

### Account Information
- tenure
- Contract
- PaperlessBilling
- PaymentMethod
- MonthlyCharges
- TotalCharges

### Service Information
- PhoneService
- MultipleLines
- InternetService
- OnlineSecurity
- OnlineBackup
- DeviceProtection
- TechSupport
- StreamingTV
- StreamingMovies

### Target Variable
`Churn` indicates whether a customer left the service.

- Yes: Customer churned.
- No: Customer stayed.

## 6. Data Quality Observations
During the initial inspection:
- The dataset contained 7,043 records and 21 columns.
- The `TotalCharges` column was initially stored as text.
- There were 11 blank values in `TotalCharges`.
- No duplicate records were found.
- The 11 blank `TotalCharges` values were associated with customers whose tenure was zero.

## 7. Data Cleaning
The following operations were performed:
1. Loaded the original CSV using Pandas.
2. Inspected the dataset structure and data types.
3. Checked for missing values.
4. Converted blank values in `TotalCharges` into zero.
5. Converted `TotalCharges` into a numerical data type.
6. Checked for duplicate records.
7. Saved the cleaned dataset in the processed data folder.

## 8. Target Variable Distribution

| Churn Status | Records | Percentage |
|---|---:|---:|
| No | 5,174 | 73.46% |
| Yes | 1,869 | 26.54% |
| Total | 7,043 | 100% |

The dataset has more retained customers than churned customers. Therefore, the target variable is imbalanced.

## 9. Final Dataset
The cleaned dataset was saved successfully at:

`data/processed/telco_customer_churn_cleaned.csv`

Final shape: 7,043 rows × 21 columns.

## 10. Conclusion
The Telco Customer Churn dataset provides customer demographics, service details, and account information required for churn analysis. After cleaning and preprocessing, it was used for exploratory data analysis and machine learning model development.