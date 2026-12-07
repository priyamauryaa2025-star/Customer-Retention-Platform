# AI-Powered Customer Intelligence and Retention Platform

**BCA Semester VI Major Project**

## 1. Project Overview

The Customer Retention Platform is a machine learning-based web application designed to predict customer churn and support customer retention decisions.

It uses historical customer data to identify customers who may be likely to leave a service provider. The application provides churn predictions, risk classifications, customer analytics, and retention recommendations.

## 2. Objectives

- Predict customer churn using machine learning.
- Identify customers with a high probability of leaving.
- Analyse customer behaviour and churn patterns.
- Provide actionable customer retention recommendations.
- Present customer insights through an interactive dashboard.

## 3. Technologies Used

- Python 3.13
- Pandas and NumPy
- Scikit-learn
- Streamlit
- Plotly
- Matplotlib
- Seaborn
- Joblib
- Docker
- Git and GitHub

## 4. Dataset

The project uses the IBM Telco Customer Churn dataset.

- Total records: 7,043
- Original columns: 21
- Target variable: Churn
- Numerical and categorical customer attributes

The dataset was cleaned and prepared before model development.

## 5. Machine Learning Models

Three machine learning models were developed and evaluated:

1. Logistic Regression
2. Random Forest Classifier
3. Balanced Logistic Regression

**Selected Model:** Balanced Logistic Regression

It was selected because it achieved the highest recall and F1-score among the evaluated models.

| Metric | Score |
|---|---:|
| Accuracy | 73.81% |
| Precision | 50.43% |
| Recall | 78.34% |
| F1-score | 61.36% |
| ROC-AUC | 84.16% |

## 6. Application Features

- Customer churn prediction
- Churn probability calculation
- Low, moderate, and high risk classification
- Retention recommendations
- Customer analytics dashboard
- Customer search using Customer ID
- Model performance information
- Customer dataset exploration

## 7. Project Structure

```text
Customer-Retention-Platform/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   └── balanced_logistic_churn_model.pkl
│
├── notebooks/
│   └── 01_data_exploration.ipynb
│
└── docs/
    ├── 01_project_scope.md
    ├── 02_requirements.md
    ├── 03_dataset_documentation.md
    ├── 04_exploratory_data_analysis.md
    ├── 05_data_preprocessing.md
    ├── 06_machine_learning.md
    ├── 07_model_evaluation.md
    ├── 08_application_prototype.md
    ├── 09_testing_and_validation.md
    ├── 10_cloud_deployment.md
    └── system_architecture.md
```

## 8. Run Locally

Clone the repository:

```bash
git clone https://github.com/priyamauryaa2025-star/Customer-Retention-Platform.git
cd Customer-Retention-Platform
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## 9. Run Using Docker

Build the Docker image:

```bash
docker build -t customer-retention-platform .
```

Run the container:

```bash
docker run -d -p 8501:8501 --name customer-retention-app customer-retention-platform
```

Open `http://localhost:8501` in your browser.

## 10. Deployment Status

- Machine learning development: Completed
- Streamlit application: Completed
- Docker containerisation: Completed
- Local Docker execution: Successfully tested
- Public cloud deployment: Pending

## 11. Project Purpose

This project demonstrates the application of machine learning, data analysis, and interactive web technologies to a real-world customer retention problem.

**Developed as part of the BCA Semester VI Major Project.**