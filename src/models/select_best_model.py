
import joblib

from pathlib import Path

BEST_MODEL_PATH = Path("saved_models/best_model.pkl")


def select_best_model(trained_models, results_df):

    print("\n========== BEST MODEL SELECTION ==========")

    best_model_name = results_df.iloc[0]["Model"]

    best_model = trained_models[best_model_name]

    joblib.dump(best_model, BEST_MODEL_PATH)

    print("Selected model:", best_model_name)
    print("Accuracy:", results_df.iloc[0]["Accuracy"])
    print("F1 Score:", results_df.iloc[0]["F1 Score"])

    print("\nBest model saved successfully:")
    print(BEST_MODEL_PATH)

    return best_model, best_model_name
