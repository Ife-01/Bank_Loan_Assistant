import joblib
import pandas as pd
from pathlib import Path

# Locate the project folder
PROJECT_DIR = Path(__file__).resolve().parent

# Load the trained model
MODEL_PATH = PROJECT_DIR / "models" / "loan_risk_model.pkl"

model_package = joblib.load(MODEL_PATH)

loan_model = model_package["model"]
threshold = model_package["threshold"]
features = model_package["features"]

def predict_loan_risk(case):

    # Convert loan case to DataFrame
    case_df = pd.DataFrame([case])

    # Arrange features in the same order used during training
    case_df = case_df[features]

    # Get probability of high risk
    probability = loan_model.predict_proba(case_df)[0][1]

    # Apply classification threshold
    prediction = int(probability >= threshold)

    if prediction == 1:
        risk_label = "HIGH RISK"
    else:
        risk_label = "LOW RISK"

    return (
        f"Prediction: {risk_label}\n"
        f"Probability of high risk: {probability:.2%}\n"
        f"Classification threshold: {threshold}"
    )