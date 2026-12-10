"""Run: python train.py. Recreates analysis, fitted artifacts, metrics and report."""
import hashlib
import json
import platform
import importlib.metadata
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from src.data_loader import load_data, ROOT, RAW
from src.analysis import analyze, save_figure
from src.train_classification import train_classification
from src.train_regression import train_regression
from src.reporting import write_report

def main():
    for folder in ["models", "data/processed", "outputs/charts", "outputs/reports"]:
        (ROOT / folder).mkdir(parents=True, exist_ok=True)
    df = load_data()
    notes = analyze(df)
    classification, models, split = train_classification(df)
    regression, actual, predicted, salary_split = train_regression(df)
    comparison = pd.DataFrame({k: {metric: v[metric] for metric in ["Accuracy", "Precision", "Recall", "F1-score", "train_accuracy"]} for k, v in classification.items()}).T
    comparison.to_csv(ROOT / "outputs/reports/model_comparison.csv", index_label="Model")
    for name, result in classification.items():
        fig, ax = plt.subplots(figsize=(6, 5))
        sns.heatmap(result["confusion_matrix"], annot=True, fmt="d", cmap="YlOrBr", cbar=False, xticklabels=["Not Placed", "Placed"], yticklabels=["Not Placed", "Placed"], ax=ax)
        ax.set(title=f"{name}: holdout confusion matrix", xlabel="Predicted outcome", ylabel="Actual outcome")
        save_figure(fig, name.lower().replace(" ", "_") + "_confusion")
    tree = models["Decision Tree"]
    importance = pd.Series(tree.named_steps["model"].feature_importances_, index=tree.named_steps["preprocessing"].get_feature_names_out()).sort_values(ascending=False)
    importance.to_csv(ROOT / "outputs/reports/feature_importance.csv", header=["importance"])
    fig, ax = plt.subplots(figsize=(9, 5))
    importance.head(12).sort_values().plot.barh(ax=ax, color="#679C37")
    ax.set(title="Decision Tree feature importance", xlabel="Impurity-based importance", ylabel="Encoded feature")
    save_figure(fig, "feature_importance")
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.scatter(actual, predicted, alpha=.75)
    low, high = min(actual.min(), predicted.min()), max(actual.max(), predicted.max())
    ax.plot([low, high], [low, high], "--", color="grey")
    ax.set(title="Salary: actual vs predicted (holdout)", xlabel="Actual salary (dataset units)", ylabel="Predicted salary (dataset units)")
    save_figure(fig, "salary_actual_predicted")
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.scatter(predicted, actual - predicted)
    ax.axhline(0, color="grey", linestyle="--")
    ax.set(title="Salary residuals (holdout)", xlabel="Predicted salary", ylabel="Actual minus predicted")
    save_figure(fig, "salary_residuals")
    pd.DataFrame({"row_index": actual.index, "actual": actual.values, "predicted": predicted}).to_csv(ROOT / "outputs/reports/salary_predictions.csv", index=False)
    results = {"classification": classification, "regression": regression,
        "classification_split": split, "salary_split": salary_split, "random_state": 42,
        "raw_sha256": hashlib.sha256(RAW.read_bytes()).hexdigest(), "python": platform.python_version(),
        "versions": {n: importlib.metadata.version(n) for n in ["numpy", "pandas", "scikit-learn", "joblib", "matplotlib", "seaborn"]}}
    (ROOT / "outputs/reports/metrics.json").write_text(json.dumps(results, indent=2))
    write_report(df, results, notes, comparison)
    print(comparison.to_string())
    print(json.dumps(regression, indent=2))

if __name__ == "__main__":
    main()
