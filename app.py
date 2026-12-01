from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
from pathlib import Path

app = Flask(__name__)
MODEL_PATH = Path(__file__).parent / "student_model.joblib"
model = joblib.load(MODEL_PATH)

FEATURES = [
    "attendance", "study_hours", "previous_score",
    "assignment_completion", "sleep_hours", "class_participation"
]

def risk_label(score):
    if score >= 75:
        return "Low risk", "low"
    if score >= 50:
        return "Moderate risk", "medium"
    return "High risk", "high"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json(force=True)
        values = [float(data[key]) for key in FEATURES]
        limits = [(0,100), (0,16), (0,100), (0,100), (0,12), (0,100)]
        for value, (low, high) in zip(values, limits):
            if not low <= value <= high:
                return jsonify({"error": f"Please enter values within {low} and {high}."}), 400

        predicted_score = float(model.predict(np.array(values).reshape(1, -1))[0])
        predicted_score = round(max(0, min(100, predicted_score)), 1)
        risk, risk_key = risk_label(predicted_score)

        suggestions = []
        if values[0] < 75:
            suggestions.append("Improve class attendance and avoid missing important lessons.")
        if values[1] < 2:
            suggestions.append("Build a consistent daily study routine, starting with focused sessions.")
        if values[2] < 50:
            suggestions.append("Revise foundational topics and practise questions from earlier assessments.")
        if values[3] < 70:
            suggestions.append("Submit all assignments and use feedback to identify weak topics.")
        if values[4] < 7:
            suggestions.append("Aim for a regular, sufficient sleep schedule to support learning.")
        if values[5] < 50:
            suggestions.append("Ask questions in class and participate in discussions when possible.")
        if not suggestions:
            suggestions.append("Keep your current habits consistent and review your progress regularly.")

        return jsonify({
            "score": predicted_score,
            "risk": risk,
            "risk_key": risk_key,
            "suggestions": suggestions,
            "note": "This is an estimate from a demo model, not an official grade."
        })
    except (KeyError, TypeError, ValueError):
        return jsonify({"error": "Please complete all fields with valid numbers."}), 400

if __name__ == "__main__":
    app.run(debug=True)
