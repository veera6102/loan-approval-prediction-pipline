
import joblib
import pandas as pd

from config import NUMERICAL_FEATURES, CATEGORICAL_FEATURES


MODEL_PATH = "saved_models/best_model.pkl"
PREPROCESSOR_PATH = "saved_models/preprocessor.pkl"


def predict_loan(input_data):

    model = joblib.load(MODEL_PATH)
    preprocessor = joblib.load(PREPROCESSOR_PATH)

    # Convert input into DataFrame
    df = pd.DataFrame([input_data])

    # Ensure correct feature order
    required_features = NUMERICAL_FEATURES + CATEGORICAL_FEATURES
    df = df[required_features]

    # Transform input
    processed_data = preprocessor.transform(df)

    # Predict
    prediction = model.predict(processed_data)[0]

    if prediction == 1:
        result = "Approved"
    else:
        result = "Rejected"

    return result
