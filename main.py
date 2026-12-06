
from src.data.data_loader import load_dataset
from src.evaluation.validation import validate_model
from src.models.select_best_model import select_best_model
from src.preprocessing.preprocess import preprocess_data
from src.features.feature_engineering import engineer_features
from src.models.train import train_models
from src.evaluation.evaluate import evaluate_models
from src.models.select_best_model import select_best_model


def main():

    df = load_dataset()

    X_train, X_test, y_train, y_test = preprocess_data(df)

    X_train_processed, X_test_processed, preprocessor = engineer_features(
        X_train, X_test
    )

    trained_models = train_models(
        X_train_processed,
        y_train
    )
    results = evaluate_models(
    trained_models,
    X_test_processed,
    y_test
    )
    best_model, best_model_name = select_best_model(
    trained_models,
    results
    )
    best_model, best_model_name = select_best_model(
    trained_models,
    results
    )
    y_pred, validation_results = validate_model(
    best_model,
    X_train_processed,
    y_train,
    X_test_processed,
    y_test
    )
    print("\n========== TRAINING SUMMARY ==========")
    print("Models trained:", len(trained_models))


if __name__ == "__main__":
    main()
