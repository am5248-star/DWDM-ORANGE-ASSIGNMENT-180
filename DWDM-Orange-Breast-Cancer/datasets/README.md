# Dataset

The assignment uses the Breast Cancer Wisconsin (Diagnostic) dataset: 569 tumour samples, 30 numeric predictors and a binary diagnosis target (357 benign, 212 malignant). The original data contains no missing values; Experiment 1 creates a simulated missing-value copy by deleting 28 values in each of five predictors.

The report identifies the dataset as the UCI dataset distributed with scikit-learn. To create a CSV from scikit-learn's bundled copy:

```powershell
python -m pip install scikit-learn pandas
python prepare_breast_cancer.py
```

This produces `breast_cancer.csv` with the 30 features and a `diagnosis` column (`benign` / `malignant`). The dataset file is generated and is not an Orange output export. For the original dataset and citation, see [UCI Machine Learning Repository — Breast Cancer Wisconsin (Diagnostic)](https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic).
