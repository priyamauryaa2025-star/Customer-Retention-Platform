# Cloud-Native Packaging and Deployment

## 1. Introduction
The project is developed as a Streamlit-based customer intelligence and retention application. This document describes the packaging and deployment approach for making the application accessible through a cloud hosting platform.

## 2. Current Application Environment
The application has been developed and tested locally using:
- Python 3.13
- Streamlit
- Pandas and NumPy
- Scikit-learn
- Joblib
- Plotly, Matplotlib and Seaborn

## 3. Project Components
The main application components are:
- `app.py`: Streamlit application.
- `data/processed/telco_customer_churn_cleaned.csv`: Cleaned customer dataset.
- `models/balanced_logistic_churn_model.pkl`: Trained machine learning pipeline.
- `docs/`: Project documentation.
- `notebooks/`: Data exploration and model development notebooks.

## 4. Dependency Management
A `requirements.txt` file will list the Python libraries required to run the application.

This helps ensure that the required dependencies can be installed consistently in another environment.

## 5. Containerisation
Docker will be used to package the application and its dependencies into a container.

The planned container configuration includes:
- A Python base image.
- Installation of project dependencies.
- Copying the application source code.
- Including the required model and dataset files.
- Exposing the Streamlit application port.
- Starting the application using Streamlit.

## 6. Cloud Deployment
The planned deployment process is:
1. Prepare the application and dependency files.
2. Create and test a Docker image.
3. Store the project source code in a GitHub repository.
4. Select a compatible cloud hosting platform.
5. Configure the application and deployment settings.
6. Deploy the application.
7. Test the live application using its public URL.

## 7. Deployment Validation
After deployment, the following functions will be tested:
- Application accessibility.
- Model loading.
- Customer churn prediction.
- Churn probability display.
- Risk classification.
- Retention recommendations.
- Customer search.
- Dashboard visualisations.

## 8. Security and Limitations
The dataset used in this academic project is a sample dataset. Any real customer information used in a production deployment would require appropriate privacy, security, and access controls.

The current cloud deployment is a planned implementation and will be marked complete only after the application has been successfully deployed and tested.

## 9. Conclusion
Containerisation and cloud deployment will make the project easier to reproduce and access outside the local development environment. Docker and a compatible cloud hosting platform will be used to package and deploy the Streamlit application.

## 11. Docker Containerisation – Implementation Completed

The Customer Retention Platform has been successfully containerised using Docker.

### Files Created
- Dockerfile
- requirements.txt
- .dockerignore

### Docker Image
Image Name: customer-retention-platform

### Docker Container
Container Name: customer-retention-app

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
5. Tested the application through http://localhost:8501.
6. Verified dashboard, customer search and churn prediction functionality.

### Current Deployment Status

Docker containerisation and local container execution are completed successfully.

Cloud hosting and public internet deployment are still pending.

## 12. Public Cloud Deployment – Completed

The Customer Retention Platform has been deployed successfully using Streamlit Community Cloud.

### Deployment Details

- Hosting Platform: Streamlit Community Cloud
- Source Repository: GitHub
- Repository: https://github.com/priyamauryaa2025-star/Customer-Retention-Platform
- Branch: main
- Main Application File: app.py

### Public Application URL

https://priyamauryaa2025-star-customer-retention-platform-app-la07yg.streamlit.app/

### Deployment Status

- GitHub repository connected: Completed
- Application deployed: Completed
- Public application URL generated: Completed

The application is now hosted online and accessible through its public URL.