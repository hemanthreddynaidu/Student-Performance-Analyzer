import pandas as pd
import joblib
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "risk_model.joblib"
REPORT_PATH = BASE_DIR / "reports"

pipeline = joblib.load(MODEL_PATH)

preprocessor = pipeline.named_steps["preprocessor"]
classifier = pipeline.named_steps["classifier"]

feature_names = preprocessor.get_feature_names_out()

importance = classifier.feature_importances_

importance_df = pd.DataFrame({
    "Feature": feature_names,
    "Importance": importance
})

importance_df = importance_df.sort_values(
    by="Importance",
    ascending=True
)

# Create graph
plt.figure(figsize=(10, 7))

plt.barh(
    importance_df["Feature"],
    importance_df["Importance"]
)

plt.title("Student Academic Risk - Feature Importance")
plt.xlabel("Importance Score")
plt.ylabel("Features")

plt.tight_layout()

# Save graph
REPORT_PATH.mkdir(parents=True, exist_ok=True)

plt.savefig(
    REPORT_PATH / "feature_importance.png",
    dpi=300
)

plt.show()

print("\nFeature importance graph saved successfully!")