
from pathlib import Path

# Project root
BASE_DIR = Path(__file__).resolve().parent

# Dataset
DATASET_PATH = BASE_DIR / "dataset" / "loan_approval_dataset.csv"

# Processed dataset
PROCESSED_DIR = BASE_DIR / "dataset" / "processed"

CLEANED_DATA_PATH = PROCESSED_DIR / "loan_data_cleaned.csv"

# Columns
ID_COLUMN = "loan_id"
TARGET_COLUMN = "loan_status"

# Numerical features
NUMERICAL_FEATURES = [
    "no_of_dependents",
    "income_annum",
    "loan_amount",
    "loan_term",
    "cibil_score",
    "residential_assets_value",
    "commercial_assets_value",
    "luxury_assets_value",
    "bank_asset_value"
]

# Categorical features
CATEGORICAL_FEATURES = [
    "education",
    "self_employed"
]

# Target encoding
TARGET_MAPPING = {
    "Approved": 1,
    "Rejected": 0
}

# Create processed directory
RANDOM_STATE = 42
TEST_SIZE = 0.20

PREPROCESSED_DIR = BASE_DIR / "dataset" / "processed"
TRAIN_DATA_PATH = PREPROCESSED_DIR / "train.csv"
TEST_DATA_PATH = PREPROCESSED_DIR / "test.csv"

PREPROCESSED_DIR.mkdir(parents=True, exist_ok=True)