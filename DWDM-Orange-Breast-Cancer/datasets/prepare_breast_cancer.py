"""Export scikit-learn's bundled Breast Cancer Wisconsin diagnostic data."""
from pathlib import Path
import pandas as pd
from sklearn.datasets import load_breast_cancer

DATA = load_breast_cancer()
frame = pd.DataFrame(DATA.data, columns=DATA.feature_names)
# sklearn encodes 0 as malignant and 1 as benign.
frame["diagnosis"] = pd.Categorical.from_codes(DATA.target, categories=["malignant", "benign"])
out = Path(__file__).with_name("breast_cancer.csv")
frame.to_csv(out, index=False)
print(f"Wrote {len(frame)} rows × {len(frame.columns)} columns to {out}")
