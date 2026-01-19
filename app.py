from flask import Flask, render_template, request

app = Flask(__name__)

# Fake model function (replace with real model later)
def predict_house_price(features):
    # Just return a sum of inputs multiplied by 1000 as a dummy prediction
    return round(sum(features) * 1000, 2)

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None
    if request.method == 'POST':
        try:
            # Collect 5 features from form
            features = [
                float(request.form['feature1']),
                float(request.form['feature2']),
                float(request.form['feature3']),
                float(request.form['feature4']),
                float(request.form['feature5'])
            ]
            prediction = predict_house_price(features)
        except ValueError:
            prediction = "Invalid input! Please enter numbers."

    return render_template('index.html', prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)
