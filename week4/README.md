# Week 4 Day 2 – Bias-Variance Tradeoff and Regularisation

## Topics Covered
- Bias and Variance
- Underfitting and Overfitting
- Linear Regression
- Ridge Regression (L2)
- Lasso Regression (L1)
- Hyperparameter Tuning using GridSearchCV

## Dataset
Scikit-learn Diabetes Dataset

- Samples: 442
- Features: 10

## Model Results

| Model | Test R² |
|---|---:|
| Linear Regression | 0.4526 |
| Ridge Regression | 0.4572 |
| Lasso Regression | 0.4669 |

## Conclusion
Lasso Regression achieved the highest test R² score among the tested models, approximately 0.4669.

GridSearchCV selected alpha=10 for Ridge and alpha=1 for Lasso.

