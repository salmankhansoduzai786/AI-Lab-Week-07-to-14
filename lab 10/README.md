# Lab 10: Iris EDA

UCI Iris dataset (Fisher, 1936), https://archive.ics.uci.edu/dataset/53/iris ; exact CSV reused from Lab 9, originally exported from scikit-learn.

Open the notebook in VS Code, select Python with pandas, matplotlib and ipykernel, then Run All. Keep iris.csv beside it.

Raw shape: (150, 5); processed shape: (149, 5). Missing values: 0; exact duplicates: 1.
Removed exact duplicates for this exercise; identical flowers may be distinct in practice. Numeric columns converted to numeric; median imputation only if missing. Missing target labels would be dropped. Species encoded setosa=0, versicolor=1, virginica=2. Raw file unchanged. No model trained.
