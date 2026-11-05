# Data Warehousing & Data Mining (DWDM) — Orange Assignment

Comprehensive laboratory practicals and experiments completed using **Orange Data Mining** on the **Breast Cancer Wisconsin (Diagnostic)** dataset.

---

## 📌 Project Overview

This repository contains practical implementations, workflows, structured datasets, and visual results for 9 foundational Data Warehousing and Data Mining practical tasks executed in Orange Data Mining.

The study explores the Breast Cancer Wisconsin (Diagnostic) dataset consisting of **569 tumor instances**, **30 continuous numeric attributes**, and a binary target diagnosis (**357 Benign, 212 Malignant**).

---

## 🧪 Experiments Summary

| # | Practical Experiment | Orange Workflow / Methods | Key Reported Result | Documentation & Details | Screenshots |
|---|----------------------|---------------------------|---------------------|--------------------------|-------------|
| **01** | **Data Cleaning** | `File` → `Impute` → `Data Table` | Imputed 140 simulated missing values across 5 columns using Average/Most Frequent method; restored all 569 complete rows. | [Experiment Notes](DWDM-Orange-Breast-Cancer/datasets/01_data_cleaning/README.md) | [Figures](DWDM-Orange-Breast-Cancer/screenshots/01_data_cleaning/) |
| **02** | **Data Reduction** | `File` → `Select Columns` → `Data Table` | Reduced 30 features down to 4 key predictors (`mean radius`, `mean texture`, `mean perimeter`, `mean area`) + diagnosis. | [Experiment Notes](DWDM-Orange-Breast-Cancer/datasets/02_data_reduction/README.md) | [Figures](DWDM-Orange-Breast-Cancer/screenshots/02_data_reduction/) |
| **03** | **Data Transformation** | `File` → `Normalize` → `Box Plot` | Scaled numeric features via Min-Max normalization to the range `[0, 1]` for fair comparison and distance calculations. | [Experiment Notes](DWDM-Orange-Breast-Cancer/datasets/03_data_transformation/README.md) | [Figures](DWDM-Orange-Breast-Cancer/screenshots/03_data_transformation/) |
| **04** | **Association Rules (Apriori)** | `File` → `Discretize` → `Association Rules` | Extracted 50 frequent itemsets and 40 strong association rules (top rule confidence = 1.000, lift = 3.01). | [Experiment Notes](DWDM-Orange-Breast-Cancer/datasets/04_association_rules/README.md) | [Figures](DWDM-Orange-Breast-Cancer/screenshots/04_association_rules/) |
| **05** | **Statistical Analysis** | `File` → `Distributions` / `Data Table` | Computed descriptive stats: overall mean radius 14.13; median mean area 458.4 (benign) vs 932.0 (malignant). | [Experiment Notes](DWDM-Orange-Breast-Cancer/datasets/05_statistical_analysis/README.md) | [Figures](DWDM-Orange-Breast-Cancer/screenshots/05_statistical_analysis/) |
| **06** | **Regression Analysis** | `File` → `Linear Regression` / `Tree` → `Test & Score` | Linear Regression achieved best performance (RMSE: 129.267, MAE: 94.870, R²: 0.865) predicting tumor area. | [Experiment Notes](DWDM-Orange-Breast-Cancer/datasets/06_regression/README.md) | [Figures](DWDM-Orange-Breast-Cancer/screenshots/06_regression/) |
| **07** | **Outlier Analysis** | `File` → `Outliers` (Distance-based) → `Scatter Plot` | Flagged 57 outlying samples using covariance/Euclidean distance; all identified extreme points corresponded to malignant tumors. | [Experiment Notes](DWDM-Orange-Breast-Cancer/datasets/07_outlier_analysis/README.md) | [Figures](DWDM-Orange-Breast-Cancer/screenshots/07_outlier_analysis/) |
| **08** | **K-Means Clustering (k=3)** | `File` → `k-Means` → `Silhouette Plot` / `Scatter Plot` | Unsupervised partitioning into 3 clusters (sizes: 320, 136, 113) with an overall silhouette score of 0.291. | [Experiment Notes](DWDM-Orange-Breast-Cancer/datasets/08_kmeans/README.md) | [Figures](DWDM-Orange-Breast-Cancer/screenshots/08_kmeans/) |
| **09** | **Simple K-Means (k=2)** | `File` → `Select Columns` → `Normalize` → `k-Means` → `Pivot Table` | Evaluated classes-to-clusters against ground truth: achieved 90.33% alignment with only 55/569 (9.67%) mismatches. | [Experiment Notes](DWDM-Orange-Breast-Cancer/datasets/09_simple_kmeans/README.md) | [Figures](DWDM-Orange-Breast-Cancer/screenshots/09_simple_kmeans/) |

---

## 📂 Repository Structure

```text
DWDM-ORANGE-ASSIGNMENT-180/
├── README.md                                  # Repository overview and experiment index
├── .gitignore                                 # Git ignore file
└── DWDM-Orange-Breast-Cancer/
    ├── README.md                              # Detailed assignment overview
    ├── datasets/
    │   ├── README.md                          # Data preparation instructions & provenance
    │   ├── prepare_breast_cancer.py           # Helper script to export dataset from scikit-learn
    │   ├── 01_data_cleaning/                  # Experiment 1 notes & results
    │   ├── 02_data_reduction/                 # Experiment 2 notes & results
    │   ├── 03_data_transformation/            # Experiment 3 notes & results
    │   ├── 04_association_rules/              # Experiment 4 notes & results
    │   ├── 05_statistical_analysis/           # Experiment 5 notes & results
    │   ├── 06_regression/                     # Experiment 6 notes & results
    │   ├── 07_outlier_analysis/               # Experiment 7 notes & results
    │   ├── 08_kmeans/                         # Experiment 8 notes & results
    │   └── 09_simple_kmeans/                  # Experiment 9 notes & results
    └── screenshots/
        ├── IMAGE-MAP.txt                      # Mapping of screenshots to original document
        ├── 00_dataset_preview/                # Dataset preview screenshots
        └── 01_data_cleaning/ ... 09_simple_kmeans/
```

---

## 🛠️ Data Preparation

To generate the `breast_cancer.csv` file from scikit-learn's bundled dataset:

```bash
cd DWDM-Orange-Breast-Cancer/datasets
python prepare_breast_cancer.py
```

Dataset Source: [UCI Machine Learning Repository — Breast Cancer Wisconsin (Diagnostic)](https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic).

---

## 📜 Acknowledgements & References
- [Orange Data Mining](https://orangedatamining.com/)
- [UCI Breast Cancer Wisconsin (Diagnostic) Dataset](https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic)
- Reference assignment structure inspired by [DWDM Orange Assignment](https://github.com/YashBardhanRoy/DWDM-Orange-Assignment)
