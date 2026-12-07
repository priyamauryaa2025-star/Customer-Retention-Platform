# Model Evaluation and Performance

## 1. Introduction
Model evaluation was performed to measure how effectively the developed machine learning models predict customer churn.

The models were evaluated using the testing dataset, which was not used for model fitting.

## 2. Evaluation Metrics

### Accuracy
Measures the proportion of all predictions that are correct.

### Precision
Measures the proportion of predicted churn cases that were actually churn cases.

### Recall
Measures the proportion of actual churn cases correctly identified by the model.

### F1-score
Provides a balance between precision and recall.

### ROC-AUC
Measures how effectively a model distinguishes between churned and retained customers across different classification thresholds.

## 3. Model Performance Comparison

| Model | Accuracy | Precision | Recall | F1-score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 80.55% | 65.72% | 55.88% | 60.40% | 84.21% |
| Random Forest | 77.00% | 55.87% | 63.64% | 59.50% | 82.24% |
| Balanced Logistic Regression | 73.81% | 50.43% | 78.34% | 61.36% | 84.16% |

## 4. Selected Model
Balanced Logistic Regression was selected as the final model.

Its recall of 78.34% indicates that it identifies a larger proportion of actual churn cases than the other evaluated models.

It also achieved the highest F1-score of 61.36%.

## 5. Trade-offs and Limitations
The selected model has lower accuracy and precision than the standard Logistic Regression model.

Its lower precision means that some customers predicted to churn may actually stay. Such false-positive predictions may lead to unnecessary retention efforts.

The model should therefore support business decisions rather than automatically determine customer treatment.

## 6. ROC-AUC Analysis
The Balanced Logistic Regression model achieved a ROC-AUC score of approximately 84.16%.

This indicates good ability to distinguish between churned and retained customers across classification thresholds.

## 7. Business Interpretation
For a customer retention platform, identifying customers who may leave is important.

The selected model prioritises recall so that more potential churn cases can be identified for further review and possible retention support.

## 8. Conclusion
The evaluation results show that Balanced Logistic Regression provides a useful balance between churn detection and overall classification performance for this project. Its limitations, particularly false-positive predictions, should be considered when interpreting the results.