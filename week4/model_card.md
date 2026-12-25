# Model Card: Adult Income Prediction

**Developer:** Vamshi Krishna  
**Project:** Cynaris AIML Internship – Week 4, Day 6  
**Model Type:** Binary Classification  
**Algorithm:** Logistic Regression

## 1. Model Overview

The Adult Income Prediction model is designed to predict whether an individual's annual income is above or below $50,000 based on demographic and employment-related features.

## 2. Intended Use

- Educational and research purposes.
- Demonstration of responsible AI practices.
- Studying bias, fairness and model explainability.

This model is not intended for actual hiring, lending or employment decisions.

## 3. Dataset

- **Dataset:** UCI Adult Income Dataset
- **Target:** Income (above $50K or at/below $50K)
- **Features:** Age, education, occupation, workclass, marital status, race and sex.

## 4. Model Evaluation

The following metrics will be used to evaluate the model:

- Accuracy
- Precision
- Recall
- F1-score

Actual evaluation results will be added after successful model training and testing.

## 5. Fairness Evaluation

Gender will be considered a protected attribute.

The AIF360 toolkit will be used to:
- Calculate Disparate Impact.
- Compare prediction outcomes between gender groups.
- Apply Reweighing as a bias mitigation technique.
- Compare fairness before and after mitigation.

Fairness results are pending completion of the experiment.

## 6. Explainability and Transparency

SHAP (SHapley Additive exPlanations) will be used to explain model predictions.

A SHAP summary plot will help identify which input features have the greatest influence on predictions.

## 7. Ethical Considerations

- Demographic information may introduce bias into model predictions.
- Historical datasets can contain existing social inequalities.
- Sensitive attributes must be handled responsibly.
- Predictions should not be treated as objective or completely unbiased decisions.

## 8. Limitations

- The dataset may not represent the current population.
- Historical bias may affect model outcomes.
- Logistic Regression may not capture complex relationships.
- Fairness metrics cannot guarantee complete fairness.
- Further validation is required before any real-world application.

## 9. Conclusion

This project demonstrates responsible AI practices through bias detection, fairness evaluation, mitigation and explainability. It highlights the importance of building transparent, accountable and fair machine learning systems.

**Project Status:** Educational prototype. Experimental results pending.

