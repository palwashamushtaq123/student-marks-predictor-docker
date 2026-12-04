from pathlib import Path
import joblib
import numpy as np
from flask import Flask, render_template, request

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "student_model.pkl"

app = Flask(__name__)

if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Model file not found at '{MODEL_PATH}'. Run your training script first."
    )

model = joblib.load(MODEL_PATH)


def run_prediction(study_hours: float) -> dict:
    hours_array = np.array([[study_hours]], dtype=float)
    raw_marks = float(model.predict(hours_array)[0])
    clamped_marks = round(float(np.clip(raw_marks, 0.0, 100.0)), 2)
    slope = round(float(model.coef_[0]), 2)
    intercept = round(float(model.intercept_), 2)

    return {
        "study_hours": study_hours,
        "predicted_marks": clamped_marks,
        "slope": slope,
        "intercept": intercept,
    }


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    hours_input = "5"

    if request.method == "POST":
        hours_input = request.form.get("study_hours", "").strip()
        try:
            hours_val = float(hours_input)
            if hours_val < 0 or hours_val > 24:
                error = "Enter study hours between 0 and 24."
            else:
                result = run_prediction(hours_val)
        except ValueError:
            error = "Please enter a valid number for study hours."

    return render_template(
        "index.html",
        result=result,
        error=error,
        hours_input=hours_input,
    )


if __name__ == "__main__":
    app.run(debug=True)