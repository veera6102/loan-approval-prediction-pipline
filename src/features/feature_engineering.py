
import joblib

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from config import NUMERICAL_FEATURES, CATEGORICAL_FEATURES


def create_preprocessor():

    numerical_transformer = StandardScaler()

    categorical_transformer = OneHotEncoder(
        handle_unknown="ignore"
    )

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "numerical",
                numerical_transformer,
                NUMERICAL_FEATURES
            ),
            (
                "categorical",
                categorical_transformer,
                CATEGORICAL_FEATURES
            )
        ]
    )

    return preprocessor


def engineer_features(X_train, X_test):

    print("\n========== FEATURE ENGINEERING ==========")

    preprocessor = create_preprocessor()

    # Fit only on training data
    X_train_processed = preprocessor.fit_transform(X_train)

    # Transform testing data
    X_test_processed = preprocessor.transform(X_test)

    print("Training feature shape:", X_train_processed.shape)
    print("Testing feature shape:", X_test_processed.shape)

    joblib.dump(
        preprocessor,
        "saved_models/preprocessor.pkl"
    )

    print("Preprocessing pipeline saved successfully.")

    return X_train_processed, X_test_processed, preprocessor
