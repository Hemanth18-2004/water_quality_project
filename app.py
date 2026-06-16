from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Get input values in CORRECT ORDER using DataFrame
        input_data = pd.DataFrame([{
            'ph': float(request.form['pH']),
            'Hardness': float(request.form['Hardness']),
            'Solids': float(request.form['Solids']),
            'Chloramines': float(request.form['Chloramines']),
            'Sulfate': float(request.form['Sulfate']),
            'Conductivity': float(request.form['Conductivity']),
            'Organic_carbon': float(request.form['Organic_carbon']),
            'Trihalomethanes': float(request.form['Trihalomethanes']),
            'Turbidity': float(request.form['Turbidity'])
        }])

        # Prediction
        prediction = model.predict(input_data)[0]

        # Probability (extra feature) 
        prob = model.predict_proba(input_data)[0][prediction] * 100

        # Your mapping (0 = Safe, 1 = Unsafe)
        if prediction == 0:
            result = "Safe for Drinking"
            risk = "Low Risk"
        else:
            result = "Unsafe Water"
            risk = "High Risk"

        # Debug (optional)
        print("Input:", input_data)
        print("Prediction:", prediction)
        print("Confidence:", prob)

        return render_template("result.html",
                               result=result,
                               risk=risk,
                               prob=round(prob, 2))

    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    app.run(debug=True)
