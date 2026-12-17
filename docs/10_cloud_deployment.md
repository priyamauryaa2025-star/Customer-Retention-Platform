# Cloud-Native Packaging and Deployment

## 1. Introduction

The project is developed as a Streamlit-based customer intelligence and retention application. This document describes the packaging, containerisation, and cloud deployment of the application.

The application has been successfully containerised using Docker and deployed through Streamlit Community Cloud.

## 2. Application Environment

The application was developed and tested using the following technologies:

- Programming Language: Python 3.13
- User Interface: Streamlit
- Data Processing: Pandas and NumPy
- Machine Learning: Scikit-learn
- Model Loading: Joblib
- Data Visualisation: Plotly, Matplotlib and Seaborn
- Containerisation: Docker
- Cloud Hosting: Streamlit Community Cloud
- Version Control: Git and GitHub

## 3. Project Components

The main application components are:

- `app.py`: Main Streamlit application.
- `data/raw/Telco-Customer-Churn.csv`: Original customer dataset.
- `data/processed/telco_customer_churn_cleaned.csv`: Cleaned customer dataset.
- `models/balanced_logistic_churn_model.pkl`: Trained machine learning pipeline.
- `docs/`: Project documentation.
- `notebooks/`: Data exploration and model development notebooks.
- `src/`: Reusable utility functions.
- `tests/`: Automated test files.
- `requirements.txt`: Python dependency list.
- `Dockerfile`: Docker container configuration.
- `.dockerignore`: Files and directories excluded from the Docker build context.

## 4. Dependency Management

A `requirements.txt` file was created to specify the Python libraries required to run the application.

The file includes:

- Streamlit
- Pandas
- Joblib
- Scikit-learn

These dependencies are installed during the Docker image build process.

## 5. Containerisation Using Docker

Docker was used to package the application and its dependencies into a container.

The Docker configuration includes:

- Python 3.13 Slim as the base image.
- Installation of project dependencies.
- Copying the application source code.
- Including the required model and dataset files.
- Exposing the Streamlit application port.
- Starting the application using Streamlit.

## 6. Docker Implementation

The application was successfully containerised using Docker.

### Files Created

- `Dockerfile`
- `requirements.txt`
- `.dockerignore`

### Docker Image

Image Name: `customer-retention-platform`

### Docker Container

Container Name: `customer-retention-app`

### Container Configuration

- Application: Streamlit
- Container Port: 8501
- Local Port: 8501
- Base Image: Python 3.13 Slim

### Implementation and Verification

1. Built the Docker image successfully.
2. Created and started the Docker container.
3. Verified that the container became healthy.
4. Confirmed that the cleaned dataset and trained model were included.
5. Tested the application through `http://localhost:8501`.
6. Verified dashboard functionality.
7. Tested customer search and churn prediction functionality.

### Implementation Status

Docker image creation, container execution, and local application testing were completed successfully.

## 7. GitHub Repository Integration

GitHub was used for version control and storing the project source code.

### Repository Details

- Platform: GitHub
- Repository: `https://github.com/priyamauryaa2025-star/Customer-Retention-Platform`
- Branch: `main`

The repository contains the application source code, dataset files, trained model, documentation, tests, and deployment configuration.

The GitHub repository was connected to Streamlit Community Cloud for public application deployment.

## 8. Public Cloud Deployment

The Customer Retention Platform was successfully deployed using Streamlit Community Cloud.

### Deployment Details

- Hosting Platform: Streamlit Community Cloud
- Source Repository: GitHub
- Branch: `main`
- Main Application File: `app.py`

### Public Application URL

https://priyamauryaa2025-star-customer-retention-platform-app-la07yg.streamlit.app/

### Deployment Process

1. Prepared the application and dependency files.
2. Uploaded and maintained the project source code in GitHub.
3. Connected the GitHub repository to Streamlit Community Cloud.
4. Selected the `main` branch.
5. Configured `app.py` as the main application file.
6. Completed the deployment.
7. Accessed and tested the application through its public URL.

## 9. Deployment Validation

The application was tested after deployment.

The following functions were verified:

- Public application accessibility.
- Machine learning model loading.
- Customer churn prediction.
- Churn probability display.
- Risk classification.
- Retention recommendations.
- Customer search.
- Dashboard visualisations.
- Customer analytics.

The application was also tested locally using Docker, and its main functionalities worked as expected.

## 10. Security and Limitations

The dataset used in this academic project is a sample IBM Telco Customer Churn dataset.

The current application is an academic prototype and is not a fully integrated enterprise CRM system.

Production-level security, enterprise access controls, live telecom system integration, and comprehensive security testing are outside the current project scope.

Any real customer information used in a production deployment would require appropriate privacy, security, and access controls.

## 11. Conclusion

The Customer Retention Platform was successfully packaged using Docker and deployed through Streamlit Community Cloud.

Docker provides a reproducible container environment for running the application, while Streamlit Community Cloud makes the application accessible through a public URL.

The completed implementation demonstrates application development, containerisation, version control, cloud deployment, and deployment validation.