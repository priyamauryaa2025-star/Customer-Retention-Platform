# Data Preprocessing and Feature Preparation

## 1. Introduction
Data preprocessing was performed to prepare the Telco Customer Churn dataset for machine learning. The objective was to convert the raw customer information into a suitable format for model training and evaluation.

## 2. Data Cleaning
The following operations were performed:
- Loaded the cleaned customer dataset using Pandas.
- Checked column names and data types.
- Identified 11 blank values in the original `TotalCharges` column.
- Replaced these blank values with zero because they corresponded to customers with zero tenure.
- Converted `TotalCharges` into a numerical data type.
- Checked for duplicate records.
- Confirmed that no duplicate records were present.

## 3. Target and Feature Selection
The target variable was:

`Churn`

The customer identifier `customerID` was excluded from model training because it identifies customers rather than representing a behavioural predictor.

The remaining 19 columns were used as input features.

## 4. Numerical Features
The numerical features were:
1. SeniorCitizen
2. tenure
3. MonthlyCharges
4. TotalCharges

## 5. Categorical Features
The categorical features were:
1. gender
2. Partner
3. Dependents
4. PhoneService
5. MultipleLines
6. InternetService
7. OnlineSecurity
8. OnlineBackup
9. DeviceProtection
10. TechSupport
11. StreamingTV
12. StreamingMovies
13. Contract
14. PaperlessBilling
15. PaymentMethod

## 6. Train-Test Split
The dataset was divided into training and testing sets using an 80:20 split.

- Training records: 5,634
- Testing records: 1,409
- Random state: 42
- Stratification: Applied using the target variable

Stratification helped preserve the churn distribution in both sets.

## 7. Feature Scaling
StandardScaler was applied to numerical features to standardise their values before model training.

## 8. Categorical Encoding
OneHotEncoder was used to convert categorical features into numerical representations.

The setting `handle_unknown="ignore"` was used to handle previously unseen categories during transformation.

## 9. Preprocessing Pipeline
A ColumnTransformer was used to apply numerical scaling and categorical encoding to the appropriate columns.

The preprocessing operations were integrated with the machine learning models using Scikit-learn pipelines.

This approach ensured that the same transformations were applied consistently during training and prediction.

## 10. Data Leakage Prevention
The train-test split was performed before model fitting. Preprocessing transformations were fitted through the training pipeline, helping prevent information from the test set from influencing model training.

## 11. Conclusion
The preprocessing process prepared numerical and categorical customer information for machine learning. The use of a structured preprocessing pipeline improved consistency, reproducibility, and reliability during model development and prediction.