import numpy as np
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report, mean_absolute_error, mean_squared_error, r2_score)

def classification_metrics(y, pred):
    return {"Accuracy": accuracy_score(y, pred), "Precision": precision_score(y, pred, zero_division=0),
            "Recall": recall_score(y, pred, zero_division=0), "F1-score": f1_score(y, pred, zero_division=0),
            "confusion_matrix": confusion_matrix(y, pred, labels=[0, 1]).tolist(),
            "report": classification_report(y, pred, labels=[0, 1], target_names=["Not Placed", "Placed"], output_dict=True, zero_division=0)}

def regression_metrics(y, pred):
    mse = mean_squared_error(y, pred)
    return {"MAE": mean_absolute_error(y, pred), "MSE": mse, "RMSE": float(np.sqrt(mse)), "R2": r2_score(y, pred)}
