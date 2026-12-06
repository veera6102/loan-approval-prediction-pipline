
import pandas as pd
import joblib

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)


def evaluate_models(trained_models, X_test, y_test):

    print("\n========== MODEL EVALUATION ==========")

    results = []

    for name, model in trained_models.items():

        print(f"\nEvaluating {name}...")

        y_pred = model.predict(X_test)

        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, zero_division=0)
        recall = recall_score(y_test, y_pred, zero_division=0)
        f1 = f1_score(y_test, y_pred, zero_division=0)

        results.append({
            "Model": name,
            "Accuracy": accuracy,
            "Precision": precision,
            "Recall": recall,
            "F1 Score": f1
        })

        print("\nClassification Report:")
        print(classification_report(
            y_test,
            y_pred,
            target_names=["Rejected", "Approved"],
            zero_division=0
        ))

        print("Confusion Matrix:")
        print(confusion_matrix(y_test, y_pred))

    results_df = pd.DataFrame(results)

    results_df = results_df.sort_values(
        by="F1 Score",
        ascending=False
    )

    print("\n========== MODEL COMPARISON ==========")
    print(results_df.to_string(index=False))

    results_df.to_csv(
        "reports/model_results/model_comparison.csv",
        index=False
    )

    print("\nEvaluation results saved successfully.")

    return results_df
