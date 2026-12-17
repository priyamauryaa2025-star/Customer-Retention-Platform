# System Architecture

## 1. Project Title

AI-Powered Customer Intelligence and Retention Platform

## 2. Architecture Overview

The system is designed as a machine-learning-based customer intelligence platform that analyses customer information, predicts customer churn, and provides retention recommendations.

The application uses Python and Streamlit for its user interface, Pandas and NumPy for data processing, and Scikit-learn for machine learning.

The system integrates customer data, a trained machine learning pipeline, prediction functionality, risk classification, customer analytics, and retention recommendations into a single application.

The application has been containerised using Docker and deployed through Streamlit Community Cloud.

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

The platform uses the IBM Telco Customer Churn dataset containing 7,043 customer records and 21 original columns.

The cleaned dataset is stored in:

`data/processed/telco_customer_churn_cleaned.csv`

### 3.3 Data Processing

Pandas and NumPy are used for data cleaning and processing.

Numerical and categorical features are prepared using a preprocessing pipeline that applies numerical scaling and categorical encoding.

### 3.4 Machine Learning Model

A Balanced Logistic Regression model is used to predict customer churn.

The trained model pipeline is saved using Joblib at:

`models/balanced_logistic_churn_model.pkl`

### 3.5 Prediction and Risk Classification

The application generates a churn prediction and probability for customer information.

Customers are classified into three risk categories:
- Low Risk: Probability below 40%.
- Moderate Risk: Probability from 40% to below 70%.
- High Risk: Probability of 70% or above.

### 3.6 Retention Recommendations

The platform provides suggested retention actions according to the customer's risk category.

These recommendations support customer engagement and retention analysis but do not guarantee that a customer will be retained.

### 3.7 Analytics Dashboard

The dashboard presents customer statistics, churn analysis, contract analysis, payment method analysis, tenure analysis, and other customer insights.

### 3.8 Customer Search

The application allows users to search for existing customer records using Customer ID.

Matching customer information is retrieved from the cleaned dataset.

### 3.9 Model Evaluation

The application displays the selected model's evaluation metrics, including accuracy, precision, recall, F1-score, and ROC-AUC.

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.13 |
| User Interface | Streamlit |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Data Visualisation | Matplotlib, Seaborn, Plotly |
| Model Storage | Joblib |
| Development Environment | Visual Studio Code and Jupyter Notebook |
| Version Control | Git and GitHub |
| Containerisation | Docker |
| Cloud Hosting | Streamlit Community Cloud |
| Automated Testing | Pytest |

## 5. System Workflow

1. The user opens the Streamlit application.
2. The user enters customer information or searches for an existing customer.
3. The application processes the customer information.
4. The trained machine learning pipeline generates a churn prediction.
5. The application displays the prediction and churn probability.
6. The application assigns a risk category.
7. The system displays suitable retention recommendations.
8. Users can explore customer analytics and model performance through the dashboard.

## 6. Architecture Components and Data Flow

The main prediction data flow is:

User Input → Streamlit Interface → Data Preprocessing → Balanced Logistic Regression Model → Churn Prediction → Risk Classification → Retention Recommendations.

The customer search and analytics dashboard use the cleaned customer dataset.

The saved machine learning pipeline contains the required preprocessing and prediction steps, ensuring consistent transformations during prediction.

## 7. Deployment Architecture

The application was developed using Python and Streamlit.

Docker was used to package the application, dependencies, trained model, and required dataset files into a container.

The Docker container was tested locally using port 8501.

The application was also deployed publicly through Streamlit Community Cloud using the GitHub repository.

### Deployment Components

- Source Code: GitHub repository.
- Application Framework: Streamlit.
- Containerisation: Docker.
- Local Container Port: 8501.
- Cloud Hosting: Streamlit Community Cloud.

### Public Application URL

https://priyamauryaa2025-star-customer-retention-platform-app-la07yg.streamlit.app/

## 8. Conclusion

The system architecture integrates customer data processing, machine learning, prediction, analytics, and retention recommendations into one application.

The completed implementation demonstrates application development, machine learning integration, containerisation, version control, and cloud deployment.

It provides a structured approach to identifying customers who may be at risk of leaving a service and supporting data-driven retention decisions.

## 9. System Architecture Diagram

The following diagram illustrates the main application components, data flow, and deployment environment.

```mermaid
flowchart TD
    A[User] --> B[Streamlit Application]

    B --> C[Customer Input]
    B --> D[Customer Search]
    B --> E[Analytics Dashboard]
    B --> F[Model Performance]

    C --> G[Data Preprocessing Pipeline]
    G --> H[Balanced Logistic Regression Model]
    H --> I[Churn Prediction and Probability]
    I --> J[Risk Classification]
    J --> K[Retention Recommendations]

    D --> L[Cleaned Customer Dataset]
    E --> L
    L --> M[Customer Records and Analytics]

    N[GitHub Repository] --> O[Docker Container]
    N --> P[Streamlit Community Cloud]
    O --> Q[Local Application]
    P --> R[Public Application URL]
```
