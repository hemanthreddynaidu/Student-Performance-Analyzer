import pandas as pd
import joblib
import json

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# ---------------- PATHS ----------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "dataset" / "college_student_management_data.csv"
MODEL_PATH = BASE_DIR / "models" / "risk_model.joblib"
REPORT_PATH = BASE_DIR / "reports" / "model_report.json"

# ---------------- LOAD DATA ----------------

df = pd.read_csv(DATA_PATH)

print("\n========== AI STUDENT RISK PREDICTION ==========")

print("\nDataset Shape:", df.shape)

# ---------------- SELECT FEATURES ----------------

# Exclude student ID, target label and enrollment status.
# Enrollment status may reflect an outcome rather than
# information available before predicting academic risk.

features = [
    "age",
    "gender",
    "major",
    "GPA",
    "course_load",
    "avg_course_grade",
    "attendance_rate",
    "lms_logins_past_month",
    "avg_session_duration_minutes",
    "assignment_submission_rate",
    "forum_participation_count",
    "video_completion_rate"
]

target = "risk_level"

X = df[features]
y = df[target]

# ---------------- IDENTIFY COLUMN TYPES ----------------

numeric_features = X.select_dtypes(
    include=["int64", "float64"]
).columns.tolist()

categorical_features = X.select_dtypes(
    include=["object"]
).columns.tolist()

# ---------------- PREPROCESSING ----------------

numeric_transformer = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="median"))
    ]
)

categorical_transformer = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ]
)

preprocessor = ColumnTransformer(
    transformers=[
        ("numeric", numeric_transformer, numeric_features),
        ("categorical", categorical_transformer, categorical_features)
    ]
)

# ---------------- RANDOM FOREST MODEL ----------------

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
)

pipeline = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("classifier", model)
    ]
)

# ---------------- SPLIT DATA ----------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining Records:", len(X_train))
print("Testing Records:", len(X_test))

# ---------------- TRAIN MODEL ----------------

print("\nTraining Random Forest Model...")

pipeline.fit(X_train, y_train)

print("Model Training Completed!")

# ---------------- EVALUATE MODEL ----------------

predictions = pipeline.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\n========== MODEL EVALUATION ==========")

print("Model Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
report = classification_report(
    y_test,
    predictions,
    output_dict=True,
    zero_division=0
)

print(classification_report(
    y_test,
    predictions,
    zero_division=0
))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

# ---------------- SAVE MODEL ----------------

MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

joblib.dump(pipeline, MODEL_PATH)

with open(REPORT_PATH, "w") as file:
    json.dump(
        {
            "accuracy": float(accuracy),
            "classification_report": report,
            "features": features
        },
        file,
        indent=4
    )

print("\nModel saved successfully!")
print("Model Location:", MODEL_PATH)

print("\nEvaluation report saved!")
print("Report Location:", REPORT_PATH)

print("\n========== PROCESS COMPLETED ==========")