"""
Creates a demo dataset and trains a Random Forest regression model.
For real deployment, replace the synthetic data with consented,
anonymised historical student records and validate the model.
"""
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import joblib

rng = np.random.default_rng(42)
n = 2500

attendance = rng.uniform(35, 100, n)
study_hours = rng.uniform(0, 8, n)
previous_score = rng.uniform(25, 100, n)
assignment_completion = rng.uniform(20, 100, n)
sleep_hours = rng.uniform(4, 10, n)
class_participation = rng.uniform(0, 100, n)

noise = rng.normal(0, 6, n)
final_score = (
    0.22 * attendance
    + 2.7 * study_hours
    + 0.30 * previous_score
    + 0.13 * assignment_completion
    + 1.1 * sleep_hours
    + 0.08 * class_participation
    - 27
    + noise
)
final_score = np.clip(final_score, 0, 100)

df = pd.DataFrame({
    "attendance": attendance,
    "study_hours": study_hours,
    "previous_score": previous_score,
    "assignment_completion": assignment_completion,
    "sleep_hours": sleep_hours,
    "class_participation": class_participation,
    "final_score": final_score
})
df.to_csv("student_data.csv", index=False)

X = df.drop(columns="final_score")
y = df["final_score"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
model = RandomForestRegressor(
    n_estimators=220, max_depth=12, min_samples_leaf=3, random_state=42
)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
print(f"MAE: {mean_absolute_error(y_test, predictions):.2f}")
print(f"R²: {r2_score(y_test, predictions):.3f}")
joblib.dump(model, "student_model.joblib")
print("Saved student_model.joblib")
