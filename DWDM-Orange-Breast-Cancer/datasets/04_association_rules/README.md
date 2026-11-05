# Association Rules — Apriori

## Aim
Association Rules — Apriori using Orange Data Mining on the Breast Cancer Wisconsin (Diagnostic) dataset.

## Workflow
File → Select Columns → Discretize → Association Rules → Data Table

## Reported result
Six numeric attributes plus diagnosis were used; numeric columns were discretized into three equal-frequency intervals. At 25% support and 85% confidence, Apriori reported 50 frequent itemsets and 40 rules. Top reported rule: benign diagnosis and medium radius ⇒ medium area (support 0.262, confidence 1.000, lift 3.01).

## Figure references
The report figures are included in ../../screenshots/. Refer to the numbered image files and IMAGE-MAP.txt to map embedded figures in document order.

## Reproduction note
The assignment document reports these settings and results. Editable Orange .ows workflows and exported result tables were not present in the supplied document.
