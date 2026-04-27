from flask import Flask, render_template, request, jsonify
from src.pipeline import model_prediction_pipeline

app = Flask(__name__)
pipeline = model_prediction_pipeline.PredictionPipeline()


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        raw = {
            "CreditScore":       request.form.get("CreditScore"),
            "Geography":         request.form.get("Geography"),
            "Gender":            request.form.get("Gender"),
            "Age":               request.form.get("Age"),
            "Tenure":            request.form.get("Tenure"),
            "Balance":           request.form.get("Balance"),
            "NumOfProducts":     request.form.get("NumOfProducts"),
            "HasCrCard":         request.form.get("HasCrCard"),
            "IsActiveMember":    request.form.get("IsActiveMember"),
            "EstimatedSalary":   request.form.get("EstimatedSalary"),
            "Complain":          request.form.get("Complain"),
            "Satisfaction Score":request.form.get("Satisfaction Score"),
            "Card Type":         request.form.get("Card Type"),
            "Point Earned":      request.form.get("Point Earned"),
        }

        result = pipeline.predict(raw)
        return render_template("index.html", result=result, form_data=raw)

    except Exception as e:
        return render_template("index.html", error=str(e), form_data=request.form)


if __name__ == "__main__":
    app.run(debug=True, port=5000)