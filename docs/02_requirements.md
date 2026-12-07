# Software Requirements Specification

## 1. Project Title
AI-Powered Customer Intelligence and Retention Platform

## 2. Introduction
The purpose of this project is to develop a customer intelligence platform that uses machine learning to predict customer churn and provide retention recommendations.

The platform helps users understand customer behaviour, identify customers at risk of leaving, and explore customer-related insights through an interactive dashboard.

## 3. Project Objectives
- Analyse customer information to understand churn patterns.
- Develop a machine learning model to predict customer churn.
- Estimate the probability of customer churn.
- Classify customers into low, moderate, and high churn-risk categories.
- Provide suggested customer retention actions.
- Display customer analytics through an interactive dashboard.
- Allow users to search and explore customer records.

## 4. Functional Requirements

| ID | Requirement |
|---|---|
| FR-01 | The system shall allow users to enter customer details. |
| FR-02 | The system shall predict whether a customer is likely to churn. |
| FR-03 | The system shall display the predicted churn probability. |
| FR-04 | The system shall classify customers into risk categories. |
| FR-05 | The system shall provide retention recommendations based on risk. |
| FR-06 | The system shall display customer analytics and visualisations. |
| FR-07 | The system shall allow users to search for customers using Customer ID. |
| FR-08 | The system shall display relevant customer information from the dataset. |
| FR-09 | The system shall display model performance metrics. |
| FR-10 | The system shall handle customer IDs that are not found. |

## 5. Non-Functional Requirements

### 5.1 Usability
The application should provide a simple and understandable interface so users can access predictions and analytics easily.

### 5.2 Performance
The application should process customer inputs and display predictions within a reasonable response time.

### 5.3 Reliability
The application should load the saved machine learning model and dataset correctly and handle invalid customer searches without crashing.

### 5.4 Maintainability
The project should use organised folders and separate documentation, datasets, notebooks, models, and application files.

### 5.5 Scalability
The application architecture should allow future improvements, including larger datasets, additional models, and cloud deployment.

### 5.6 Security
Customer data should be handled responsibly. Any future production deployment should use appropriate access controls and secure data storage.

## 6. Hardware Requirements
- Laptop or desktop computer
- Minimum 4 GB RAM recommended
- Internet connection for cloud deployment and online access
- Sufficient storage for datasets, model files, and project dependencies

## 7. Software Requirements

| Software | Purpose |
|---|---|
| Python 3.13 | Programming language |
| Visual Studio Code | Code editor |
| Jupyter Notebook | Data analysis and model development |
| Streamlit | Web application |
| Pandas and NumPy | Data processing |
| Scikit-learn | Machine learning |
| Matplotlib, Seaborn and Plotly | Data visualisation |
| Joblib | Saving and loading the trained model |

## 8. Users of the System
The intended users include:
- Customer relationship management teams
- Business analysts
- Customer retention teams
- Researchers and project evaluators

## 9. Scope Limitations
- The current project uses the Telco Customer Churn dataset.
- Predictions are based on patterns learned from the available dataset.
- Retention recommendations are suggested actions and do not guarantee that a customer will be retained.
- The current application is a project prototype, not a fully integrated enterprise CRM system.
- Cloud deployment and production-level security are planned implementation stages.

## 10. Conclusion
The requirements define the expected functionality, usability, performance, reliability, and technical environment of the Customer Intelligence and Retention Platform. These requirements guide the development, testing, and future deployment of the application.