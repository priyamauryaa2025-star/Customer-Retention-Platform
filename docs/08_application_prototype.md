# Application Prototype Documentation

## 1. Introduction

The project prototype is an interactive web application developed using Streamlit.

It integrates the trained machine learning model with customer information and analytics to support customer churn prediction and retention analysis.

## 2. Application Technology

- Programming Language: Python
- User Interface: Streamlit
- Data Processing: Pandas and NumPy
- Machine Learning: Scikit-learn
- Model Loading: Joblib
- Data Visualisation: Plotly, Matplotlib and Seaborn

## 3. Main Application Features

### 3.1 Customer Churn Prediction

Users can enter customer details through an interactive form.

The application processes the input and displays:
- Predicted customer churn status.
- Predicted churn probability.
- Customer risk category.

### 3.2 Risk Classification

The application classifies customers based on predicted churn probability.

- Low Risk: Below 40%.
- Moderate Risk: 40% to below 70%.
- High Risk: 70% or above.

### 3.3 Retention Recommendations

The application displays suggested retention actions based on the customer's risk category.

These include customer engagement, satisfaction checks, sharing relevant service benefits, and monitoring customer activity.

### 3.4 Customer Analytics Dashboard

The dashboard displays:
- Total customer records.
- Churned customers.
- Retained customers.
- Overall churn rate.
- Contract-wise churn analysis.
- Tenure analysis.
- Monthly charges analysis.
- Payment method analysis.
- Internet service analysis.
- Additional service analysis.

### 3.5 Customer Search

Users can search for customer records using Customer ID.

The application displays available customer details when a matching record is found and handles invalid IDs without crashing.

### 3.6 Model Performance

The application displays the selected model's performance metrics:
- Accuracy: 73.81%
- Precision: 50.43%
- Recall: 78.34%
- F1-score: 61.36%
- ROC-AUC: 84.16%

## 4. Application Workflow

1. The user opens the Streamlit application.
2. The user selects the required functionality.
3. Customer details are entered or an existing customer is searched.
4. The application processes the information.
5. The saved machine learning model generates a prediction.
6. The application displays the prediction and probability.
7. Risk classification and retention recommendations are displayed.
8. The user can explore customer analytics and model performance.

## 5. Prototype Testing

The prototype was tested locally, using Docker, and through its deployed Streamlit Community Cloud application.

The following functions were checked:
- Model loading.
- Customer churn predictions.
- Churn probability display.
- Risk classification.
- Retention recommendations.
- Customer search.
- Invalid customer ID handling.
- Dashboard charts and metrics.

The application was observed to work correctly during the reported tests across these environments.

## 6. Conclusion

The Streamlit prototype brings machine learning predictions, customer analytics, customer search, and retention recommendations together in a single interactive platform. It demonstrates how customer data can be used to support data-driven retention decisions.