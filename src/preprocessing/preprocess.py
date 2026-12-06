
import pandas as pd

from sklearn.model_selection import train_test_split

from config import (
    ID_COLUMN,
    TARGET_COLUMN,
    TARGET_MAPPING,
    TEST_SIZE,
    RANDOM_STATE,
    TRAIN_DATA_PATH,
    TEST_DATA_PATH
)


def preprocess_data(df):

    print("\n========== DATA PREPROCESSING ==========")

    df = df.copy()

    # 1. Remove unnecessary ID column
    df = df.drop(columns=[ID_COLUMN])

    # 2. Clean categorical values
    categorical_columns = ["education", "self_employed"]

    for col in categorical_columns:
        df[col] = df[col].astype(str).str.strip()

    # 3. Clean target values
    df[TARGET_COLUMN] = (
        df[TARGET_COLUMN].astype(str).str.strip()
    )

    # 4. Encode target variable
    df[TARGET_COLUMN] = df[TARGET_COLUMN].map(TARGET_MAPPING)

    if df[TARGET_COLUMN].isnull().any():
        raise ValueError("Invalid target values found.")

    # 5. Separate features and target
    X = df.drop(columns=[TARGET_COLUMN])
    y = df[TARGET_COLUMN]

    # 6. Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
        stratify=y
    )

    # 7. Save split datasets
    train_df = X_train.copy()
    train_df[TARGET_COLUMN] = y_train

    test_df = X_test.copy()
    test_df[TARGET_COLUMN] = y_test

    train_df.to_csv(TRAIN_DATA_PATH, index=False)
    test_df.to_csv(TEST_DATA_PATH, index=False)

    print("\nTraining shape:", train_df.shape)
    print("Testing shape:", test_df.shape)

    print("\nTraining target distribution:")
    print(y_train.value_counts())

    print("\nTesting target distribution:")
    print(y_test.value_counts())

    print("\nPreprocessing completed successfully.")

    return X_train, X_test, y_train, y_test
