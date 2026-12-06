
from pathlib import Path
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal

# Import project configuration
from config import (
    BASE_DIR,
    NUMERICAL_FEATURES,
    CATEGORICAL_FEATURES
)

# 1. APPLICATION INITIALIZATION

app = FastAPI(
    title="Loan Approval Prediction API",
    description="Machine Learning API for predicting loan approval status.",
    version="1.0.0"
)

# 2. LOAD TRAINED MODEL AND PREPROCESSOR

MODEL_PATH = BASE_DIR / "saved_models" / "best_model.pkl"
PREPROCESSOR_PATH = BASE_DIR / "saved_models" / "preprocessor.pkl"

if not MODEL_PATH.exists():
    raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

if not PREPROCESSOR_PATH.exists():
    raise FileNotFoundError(f"Preprocessor not found: {PREPROCESSOR_PATH}")

model = joblib.load(MODEL_PATH)
preprocessor = joblib.load(PREPROCESSOR_PATH)


# --------------------------------------------------
# 3. INPUT DATA VALIDATION
# --------------------------------------------------


class LoanApplication(BaseModel):

    no_of_dependents: int = Field(ge=0)

    education: Literal["Graduate", "Not Graduate"]
    self_employed: Literal["Yes", "No"]

    income_annum: float = Field(ge=0)
    loan_amount: float = Field(ge=0)
    loan_term: float = Field(gt=0)
    cibil_score: int = Field(ge=0, le=900)

    residential_assets_value: float
    commercial_assets_value: float
    luxury_assets_value: float
    bank_asset_value: float


# --------------------------------------------------
# 4. HOME ENDPOINT
# --------------------------------------------------

@app.get("/")
def home():
    return {
        "message": "Loan Approval Prediction API is running",
        "status": "success"
    }


# --------------------------------------------------
# 5. HEALTH CHECK ENDPOINT
# --------------------------------------------------

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "model_loaded": model is not None,
        "preprocessor_loaded": preprocessor is not None
    }


# --------------------------------------------------
# 6. LOAN PREDICTION ENDPOINT
# --------------------------------------------------

@app.post("/predict")
def predict_loan(application: LoanApplication):

    try:

        input_data = application.model_dump()

        input_df = pd.DataFrame([input_data])

        required_features = (
            NUMERICAL_FEATURES + CATEGORICAL_FEATURES
        )

        input_df = input_df[required_features]

        processed_data = preprocessor.transform(input_df)

        prediction = model.predict(processed_data)[0]

        result = "Approved" if prediction == 1 else "Rejected"

        return {
            "prediction": result,
            "prediction_value": int(prediction),
            "status": "success"
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Prediction failed. Check the server logs."
        )
