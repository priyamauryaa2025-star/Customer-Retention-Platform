# Exploratory Data Analysis (EDA)

## 1. Introduction
Exploratory Data Analysis was performed to understand the Telco Customer Churn dataset, identify patterns in customer behaviour, and examine factors associated with customer churn.

Python libraries including Pandas, NumPy, Matplotlib, Seaborn, and Plotly were used for data analysis and visualisation.

## 2. Dataset Overview
- Total customer records: 7,043
- Total original columns: 21
- Target variable: Churn
- Retained customers: 5,174
- Churned customers: 1,869
- Overall churn rate: 26.54%

## 3. Target Variable Analysis
The target variable `Churn` contains two categories:
- No: 5,174 customers (73.46%)
- Yes: 1,869 customers (26.54%)

The dataset has an imbalanced target distribution because the number of retained customers is higher than the number of churned customers.

## 4. Contract Analysis
The analysis found that month-to-month contract customers have the highest churn rate of approximately 42.71%.

This suggests that customers without long-term contracts may be more likely to discontinue their services.

## 5. Payment Method Analysis
Electronic check customers have the highest churn rate of approximately 45%.

This indicates an association between payment method and customer churn in the dataset.

## 6. Internet Service Analysis
Internet service categories were compared to understand differences in customer churn patterns.

The analysis helps identify customer groups that may require additional retention attention.

## 7. Tenure Analysis
Customer tenure was examined to understand how the length of the customer relationship relates to churn.

Tenure is an important feature in the dataset and was included in machine learning model development.

## 8. Monthly Charges Analysis
Monthly charges were analysed to understand whether customer billing amounts are associated with churn behaviour.

The analysis helps identify customer segments with different billing patterns.

## 9. Additional Service Analysis
Additional services such as Online Security, Online Backup, Device Protection, Tech Support, Streaming TV, and Streaming Movies were explored.

These features help describe customer service usage and provide useful inputs for churn prediction.

## 10. Key Findings
1. The overall customer churn rate is 26.54%.
2. Month-to-month contract customers have the highest observed churn rate of approximately 42.71%.
3. Electronic check customers have the highest observed churn rate of approximately 45%.
4. Customer tenure is an important factor to examine when analysing churn.
5. Customer charges and subscribed services provide additional information for understanding churn patterns.

## 11. Business Interpretation
The findings suggest that customer retention efforts can focus on customers with month-to-month contracts, electronic check payments, shorter tenure, and service-related concerns.

These are observed associations in the dataset and do not establish that any single feature causes churn.

## 12. Conclusion
EDA helped identify important customer behaviour patterns and supported feature selection and machine learning model development. The findings were also used to guide the customer analytics dashboard and retention recommendations.