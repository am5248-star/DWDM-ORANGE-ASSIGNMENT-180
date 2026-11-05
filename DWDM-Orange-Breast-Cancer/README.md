# DWDM Orange Assignment — Breast Cancer Classification and Mining

Data Warehousing and Data Mining practicals completed with Orange Data Mining using the Breast Cancer Wisconsin (Diagnostic) dataset. This project adapts the organization of the [reference DWDM Orange Assignment](https://github.com/YashBardhanRoy/DWDM-Orange-Assignment) to the experiments, settings, results and figures in the supplied breast cancer tutorial.

## Dataset

The dataset contains 569 tumour samples, 30 numeric features and the diagnosis class (357 benign, 212 malignant). See [`datasets/README.md`](datasets/README.md) for data provenance and CSV preparation instructions. Experiment 1 uses a simulated missing-value variant; the original dataset has no missing values.

## Experiments

| # | Practical | Key reported result | Details | Figures |
|---|---|---|---|---|
| 01 | Data Cleaning | Imputed 140 simulated missing cells; cleaned table has no missing data. | [Notes](datasets/01_data_cleaning/README.md) | [Images](screenshots/01_data_cleaning/) |
| 02 | Data Reduction | Retained 4 predictors plus diagnosis. | [Notes](datasets/02_data_reduction/README.md) | [Images](screenshots/02_data_reduction/) |
| 03 | Data Transformation | Min-max normalized numeric values to [0, 1]. | [Notes](datasets/03_data_transformation/README.md) | [Images](screenshots/03_data_transformation/) |
| 04 | Association Rules — Apriori | 50 frequent itemsets, 40 rules; top rule confidence 1.000, lift 3.01. | [Notes](datasets/04_association_rules/README.md) | [Images](screenshots/04_association_rules/) |
| 05 | Statistical Analysis | Mean radius 14.13; median mean area 458.4 benign vs 932.0 malignant. | [Notes](datasets/05_statistical_analysis/README.md) | [Images](screenshots/05_statistical_analysis/) |
| 06 | Regression | Linear Regression best: RMSE 129.267, MAE 94.870, R² 0.865. | [Notes](datasets/06_regression/README.md) | [Images](screenshots/06_regression/) |
| 07 | Outlier Analysis | 57 samples flagged; report says all were malignant. | [Notes](datasets/07_outlier_analysis/README.md) | [Images](screenshots/07_outlier_analysis/) |
| 08 | K-Means (k=3) | Cluster sizes 320, 136, 113; silhouette 0.291. | [Notes](datasets/08_kmeans/README.md) | [Images](screenshots/08_kmeans/) |
| 09 | Simple K-Means (k=2) | 55/569 mismatches (9.67%) against diagnosis. | [Notes](datasets/09_simple_kmeans/README.md) | [Images](screenshots/09_simple_kmeans/) |

## Repository structure

```text
DWDM-Orange-Breast-Cancer/
├── README.md
├── datasets/
│   ├── README.md
│   ├── prepare_breast_cancer.py
│   └── 01_data_cleaning/ ... 09_simple_kmeans/
└── screenshots/
    ├── IMAGE-MAP.txt
    ├── 00_dataset_preview/
    └── 01_data_cleaning/ ... 09_simple_kmeans/
```

## Screenshots

The numbered PNGs are extracted from the supplied DOCX. They retain the document's inline image order; consult [`screenshots/IMAGE-MAP.txt`](screenshots/IMAGE-MAP.txt) for the DOCX media mapping. The DOCX's figure captions and experiment descriptions are retained in the experiment notes. The full source DOCX is not copied into this project.

## Notes

- Findings and numerical results are transcribed from the supplied assignment document; they have not been independently rerun in Orange.
- Editable Orange `.ows` workflows and exported Orange result tables were not included in the supplied document.
- The CSV generator uses scikit-learn's bundled dataset and writes a prepared dataset file when run.
