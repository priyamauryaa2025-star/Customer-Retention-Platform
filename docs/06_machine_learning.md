# Machine Learning Model Development

## 1. Introduction

Machine learning was used to predict customer churn based on customer demographics, subscribed services, contract information, and account details.

The project uses Scikit-learn to develop, train, and evaluate classification models.

## 2. Problem Type

This project is a supervised machine learning classification problem.

The target variable is `Churn`, which contains two classes:
- Yes: Customer churned.
- No: Customer stayed.

## 3. Input Features

The model uses 19 customer features after excluding:
- `customerID`, because it is an identifier.
- `Churn`, because it is the target variable.

Numerical and categorical features are processed using a preprocessing pipeline.

## 4. Models Developed

Three classification models were developed and compared:

1. Logistic Regression
2. Random Forest Classifier
3. Balanced Logistic Regression

## 5. Model Training

The dataset was split into training and testing sets using an 80:20 stratified split.

- Training records: 5,634
- Testing records: 1,409
- Random state: 42

The preprocessing pipeline was integrated with the machine learning models.

## 6. Class Imbalance

The dataset contains approximately 73.46% retained customers and 26.54% churned customers.

To improve the model's ability to identify churned customers, a class-balanced Logistic Regression model was also developed.

## 7. Model Comparison

| Model | Accuracy | Precision | Recall | F1-score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 80.55% | 65.72% | 55.88% | 60.40% | 84.21% |
| Random Forest | 77.00% | 55.87% | 63.64% | 59.50% | 82.24% |
| Balanced Logistic Regression | 73.81% | 50.43% | 78.34% | 61.36% | 84.16% |

## 8. Selected Model

Balanced Logistic Regression was selected for the application.

The model achieved:
- Accuracy: 73.81%
- Precision: 50.43%
- Recall: 78.34%
- F1-score: 61.36%
- ROC-AUC: 84.16%

Balanced Logistic Regression was selected because it achieved the highest recall (78.34%) and F1-score (61.36%) among the three evaluated models.

Its higher recall means that it identifies a larger proportion of actual churned customers, which is important for a customer retention platform.

However, this improvement comes with a trade-off: the model has lower accuracy and precision than standard Logistic Regression. This may result in more customers being incorrectly flagged as potential churners.

The model was therefore selected based on the project's priority of identifying at-risk customers rather than maximising overall accuracy alone.

## 9. Model Storage

The trained model pipeline was saved using Joblib.

File location:

`models/balanced_logistic_churn_model.pkl`

The Streamlit application loads this saved model to generate customer churn predictions.

## 10. Conclusion

Three machine learning models were developed and compared. Balanced Logistic Regression was selected because it identifies a higher proportion of churned customers, which supports the project's objective of identifying customers who may need retention attention.