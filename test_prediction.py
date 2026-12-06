
from src.models.predict import predict_loan


sample_loan = {
    "no_of_dependents": 2,
    "education": "Graduate",
    "self_employed": "No",
    "income_annum": 5000000,
    "loan_amount": 15000000,
    "loan_term": 10,
    "cibil_score": 750,
    "residential_assets_value": 5000000,
    "commercial_assets_value": 3000000,
    "luxury_assets_value": 7000000,
    "bank_asset_value": 2000000
}

result = predict_loan(sample_loan)

print("\n========== LOAN PREDICTION ==========")
print("Prediction:", result)
