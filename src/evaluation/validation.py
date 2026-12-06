
import joblib
import pandas as pd

from sklearn.model_selection import cross_val_score
from sklearn.metrics import confusion_matrix, classification_report


def validate_model(
    best_model,
    X_train,
    y_train,
    X_test,
    y_test
):

    print("\n========== MODEL VALIDATION ==========")

    # 1. Cross-validation on training data
    cv_scores = cross_val_score(
        best_model,
        X_train,
        y_train,
        cv=5,
        scoring="f1"
    )

    print("\n5-Fold Cross-Validation F1 Scores:")
    print(cv_scores)

    print("Average CV F1 Score:", cv_scores.mean())

    # 2. Test predictions
    y_pred = best_model.predict(X_test)

    # 3. Confusion matrix
    cm = confusion_matrix(y_test, y_pred)

    print("\nConfusion Matrix:")
    print(cm)

    # 4. Classification report
    report = classification_report(
        y_test,
        y_pred,
        target_names=["Rejected", "Approved"],
        output_dict=True,
        zero_division=0
    )

    print("\nClassification Report:")
    print(classification_report(
        y_test,
        y_pred,
        target_names=["Rejected", "Approved"],
        zero_division=0
    ))

    # 5. Save validation results
    validation_results = {
        "Average_CV_F1": cv_scores.mean(),
        "CV_Standard_Deviation": cv_scores.std(),
        "Test_Accuracy": best_model.score(X_test, y_test),
        "Confusion_Matrix": cm.tolist()
    }

    joblib.dump(
        validation_results,
        "reports/model_results/validation_results.pkl"
    )

    pd.DataFrame(report).transpose().to_csv(
        "reports/model_results/classification_report.csv"
    )

    print("\nValidation results saved successfully.")

    return y_pred, validation_results
