from flask import Flask, render_template, request
from predictor import FEATURES, predict
app = Flask(__name__)
@app.route('/', methods=['GET','POST'])
def index():
    values = request.form if request.method == 'POST' else {}
    result = error = None
    if request.method == 'POST':
        try:
            result = predict(values)
        except ValueError as exc:
            error = str(exc)
    return render_template('index.html', features=FEATURES, values=values, result=result, error=error), 400 if error else 200
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
