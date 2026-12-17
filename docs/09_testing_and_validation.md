# Testing and Validation

## 1. Introduction

Testing and validation were performed to check whether the Customer Intelligence and Retention Platform works as expected.

The application was tested locally using Streamlit, inside a Docker container, and through its deployed Streamlit Community Cloud application.

## 2. Testing Objectives

- Verify that the machine learning model loads successfully.
- Check customer churn predictions.
- Verify churn probability calculations and risk classification.
- Check retention recommendations.
- Test customer search functionality.
- Verify dashboard charts and analytics.
- Check application behaviour for invalid customer IDs.

## 3. Functional Test Cases

| Test ID | Test Scenario | Expected Result | Observed Result |
|---|---|---|---|
| TC-01 | Load the Streamlit application | Application opens successfully | Passed |
| TC-02 | Load the saved ML model | Model loads without errors | Passed |
| TC-03 | Enter customer information | Prediction is generated | Passed |
| TC-04 | Generate a low-risk prediction | Probability and risk category are displayed | Passed |
| TC-05 | Generate a high-risk prediction | Probability and risk category are displayed | Passed |
| TC-06 | View retention recommendations | Recommendations are displayed | Passed |
| TC-07 | Search using a valid Customer ID | Customer record is displayed | Passed |
| TC-08 | Search using an invalid Customer ID | Not-found message is displayed without crashing | Passed |
| TC-09 | Open the analytics dashboard | Dashboard metrics and charts are displayed | Passed |
| TC-10 | View model performance | Evaluation metrics are displayed | Passed |

## 4. Prediction Testing

Different customer profiles were entered to verify the prediction functionality.

Observed test outputs included:
- A customer profile with a predicted churn probability of 77.26%, classified as high risk.
- A customer profile with a predicted churn probability of 1.64%, classified as low risk.
- Other tested profiles produced probabilities of 20.37% and 22.62%, both classified as low risk.

These results demonstrate that the application can generate different predictions for different customer profiles.

## 5. Customer Search Testing

The customer search feature was tested using:

Valid Customer ID: `7590-VHVEG`

Observed result:
- Customer record found.
- Tenure: 1 month.
- Monthly Charges: $29.85.
- Total Charges: $29.85.
- Contract: Month-to-month.
- Internet Service: DSL.
- Payment Method: Electronic check.

Invalid Customer ID: `INVALID-123`

Observed result: The application displayed a not-found message without crashing.

## 6. Dashboard Validation

The dashboard displayed the following dataset statistics:

| Metric | Observed Value |
|---|---:|
| Total Customers | 7,043 |
| Churned Customers | 1,869 |
| Retained Customers | 5,174 |
| Churn Rate | 26.54% |

The dashboard charts and customer analytics sections were also checked.

## 7. Model Validation

The selected Balanced Logistic Regression model displayed the following evaluation results:

- Accuracy: 73.81%
- Precision: 50.43%
- Recall: 78.34%
- F1-score: 61.36%
- ROC-AUC: 84.16%

## 8. Testing Limitations

The project includes functional testing and automated unit testing. The application was also tested locally, using Docker, and through Streamlit Community Cloud.

However, comprehensive production-level security testing, load testing, and performance testing have not been performed.

The application is an academic prototype and requires further validation before being used in a production enterprise environment.

## 9. Conclusion

The testing results confirmed that the main prediction, customer search, dashboard, and model performance features worked during testing.

Automated testing using Pytest also confirmed that all eight implemented tests passed successfully.

The application was tested locally, packaged and tested using Docker, and deployed successfully through Streamlit Community Cloud.

## 10. Automated Testing Results

Automated testing was implemented using Pytest.

### Test Files

- `tests/test_utils.py`
- `tests/test_dataset.py`

### Test Coverage

1. Customer tenure classification.
2. New customer classification.
3. Medium-term customer classification.
4. Long-term customer classification.
5. Boundary testing at 12 and 36 months.
6. Dataset file existence.
7. Dataset record count validation.
8. Required dataset column validation.

### Test Execution

Command:

```bash
python -m pytest tests/ -v
```

### Results

- Total test cases: 8
- Passed: 8
- Failed: 0

All eight automated tests passed successfully.