# Lab 11: Iris model training
Salman Zahoor | 037 | BS AI 3A

Open the notebook in VS Code with the environment.yml dependencies and select Run All. Keep the processed CSV beside the notebook. The CSV is copied unchanged from Lab 10. Species: setosa=0, versicolor=1, virginica=2. Source: https://archive.ics.uci.edu/dataset/53/iris . Model: depth-3 decision tree, stratified 80/20 split, seed 42. Only load trusted joblib files.

Accuracy: 0.9667
Precision (macro): 0.9697
Recall (macro): 0.9667
F1 (macro): 0.9666
Confusion matrix:
 [[10  0  0]
 [ 0  9  1]
 [ 0  0 10]]

Reloaded model predictions match; train/test sets do not overlap.
Single sample prediction: 1
