# System Architecture

## 1. Project Title
AI-Powered Customer Intelligence and Retention Platform

## 2. Architecture Overview
The system is designed as a machine-learning-based customer intelligence platform that analyses customer information, predicts customer churn, and provides retention recommendations.

The application uses Python and Streamlit for its user interface, Pandas and NumPy for data processing, and Scikit-learn for machine learning.

## 3. Main System Components

### 3.1 User Interface
The Streamlit application allows users to:
- Enter customer information.
- Generate churn predictions.
- View predicted churn probability.
- Search for existing customer records.
- Explore customer analytics and visualisations.
- View retention recommendations.

### 3.2 Dataset
The platform uses the Telco Customer Churn dataset containing 7,043 customer records and 21 original columns.

The cleaned dataset is stored in:
`data/processed/telco_customer_churn_cleaned.csv`

### 3.3 Data Processing
Pandas and NumPy are used for data cleaning and processing. Numerical and categorical features are prepared for machine learning.

### 3.4 Machine Learning Model
A Balanced Logistic Regression model is used to predict customer churn.

The trained model is saved at:
`models/balanced_logistic_churn_model.pkl`

### 3.5 Prediction and Risk Classification
The application generates a churn prediction and probability for customer information.

Customers are classified into three risk categories:
- Low Risk: Probability below 40%.
- Moderate Risk: Probability from 40% to below 70%.
- High Risk: Probability of 70% or above.

### 3.6 Retention Recommendations
The platform provides suggested retention actions according to the customer's risk category.

### 3.7 Analytics Dashboard
The dashboard presents customer statistics, churn trends, contract analysis, payment method analysis, tenure analysis, and other customer insights.

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| User Interface | Streamlit |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Data Visualisation | Matplotlib, Seaborn, Plotly |
| Model Storage | Joblib |
| Development Environment | Visual Studio Code and Jupyter Notebook |

## 5. System Workflow

1. The user opens the Streamlit application.
2. The user enters customer information or searches for a customer.
3. The application processes the customer information.
4. The trained machine learning pipeline generates a churn prediction.
5. The application displays the prediction and churn probability.
6. The application assigns a risk category.
7. The system displays suitable retention recommendations.
8. Users can explore customer analytics through the dashboard.

## 6. Architecture Components and Data Flow

The main data flow is:

User Input → Streamlit Interface → Data Preprocessing → Trained Machine Learning Model → Churn Prediction → Risk Classification → Retention Recommendations.

The analytics dashboard and customer search functionality use the cleaned customer dataset.

## 7. Deployment Architecture

The application currently runs locally using Streamlit. Containerisation and cloud deployment are planned as the next implementation stage.

## 8. Conclusion

The proposed architecture integrates customer data processing, machine learning, prediction, analytics, and retention recommendations into one application. It provides a structured approach to identifying customers who may be at risk of leaving a service and supporting data-driven retention decisions.

Step 4 completed

Your `system_architecture.md` documentation is saved.

## **Step 5 — Add the architecture diagram**


## 9. System Architecture Diagram

flowchart TD
    A[User] --> B[Streamlit Application]

    B --> C[Customer Input]
    B --> D[Customer Search]
    B --> E[Analytics Dashboard]

    C --> F[Data Preprocessing]
    F --> G[Balanced Logistic Regression Model]
    G --> H[Churn Prediction]
    H --> I[Risk Classification]
    I --> J[Retention Recommendations]

    D --> K[Cleaned Customer Dataset]
    E --> K
    K --> L[Customer Records and Analytics]

    