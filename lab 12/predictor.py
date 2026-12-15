from pathlib import Path
import math
import joblib
import pandas as pd
FEATURES = ['sepal_length','sepal_width','petal_length','petal_width']
CLASSES = {0:'Setosa',1:'Versicolor',2:'Virginica'}
model = joblib.load(Path(__file__).with_name('model.pkl'))
def predict(values):
    try:
        numbers = [float(values.get(f,'')) for f in FEATURES]
    except (ValueError, TypeError):
        raise ValueError('Enter a numeric value for every feature.') from None
    if not all(math.isfinite(n) and n > 0 for n in numbers):
        raise ValueError('All measurements must be finite and greater than zero.')
    return CLASSES[int(model.predict(pd.DataFrame([numbers],columns=FEATURES))[0])]
