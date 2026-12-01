# Student Performance Predictor

A Flask web app that uses a **Random Forest Regression** model to estimate a student's likely final score from six learning indicators.

## Features
- Responsive dashboard UI
- Inputs for attendance, study hours, previous score, assignment completion, sleep and class participation
- ML-based score estimate and risk band
- Personalised study suggestions based on entered indicators
- Demo dataset generation and model training script

## Run locally

Python 3.10+ recommended.

```bash
# 1. Open this folder in VS Code / terminal
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Train the model (creates student_model.joblib and student_data.csv)
python train_model.py

# 4. Start the web app
python app.py
```

Open http://127.0.0.1:5000

## Model and dataset note
The included training script creates **synthetic demonstration data**. Its predictions are useful for demonstrating the ML workflow and interface only; they are not validated educational predictions and should not be used for grading, admissions, discipline, or other high-impact decisions. For a credible model, use an appropriate real dataset with permission, remove direct identifiers, check for bias, evaluate on held-out data, and clearly communicate uncertainty.

## Inputs
| Input | Expected range |
|---|---:|
| Attendance | 0–100% |
| Daily study hours | 0–16 |
| Previous score | 0–100 |
| Assignment completion | 0–100% |
| Sleep hours | 0–12 |
| Class participation | 0–100 |

The predicted score is clamped to 0–100. The risk band is a simple demo threshold, not a diagnosis of a student.
