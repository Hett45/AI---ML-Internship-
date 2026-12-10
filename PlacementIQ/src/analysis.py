"""Reproducible EDA figures and interpretations calculated from observed data."""
import io
import json
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from .data_loader import ROOT, NUMERIC, CATEGORICAL, RAW
sns.set_theme(style="whitegrid", palette=["#679C37", "#7E879B", "#AA90DA"], rc={"figure.facecolor":"#F7F8FA", "axes.facecolor":"#F7F8FA", "text.color":"#20242C", "axes.labelcolor":"#20242C", "grid.color":"#E1E4E9"})
CHARTS = ROOT / "outputs/charts"

def save_figure(fig, name):
    fig.tight_layout()
    fig.savefig(CHARTS / f"{name}.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

def analyze(df):
    raw = pd.read_csv(RAW)
    buf = io.StringIO()
    raw.info(buf=buf)
    inspection = {"shape": list(raw.shape), "columns": list(raw.columns),
        "dtypes": raw.dtypes.astype(str).to_dict(), "missing": raw.isna().sum().to_dict(),
        "duplicate_rows": int(raw.duplicated().sum()), "categories": {c: raw[c].unique().tolist() for c in CATEGORICAL + ["gender", "status"]},
        "class_balance": raw.status.value_counts().to_dict(), "info": buf.getvalue(),
        "suspicious_values": "Percentages within 0–100; observed salaries positive. High salary values retained as plausible observations, not automatically deleted."}
    (ROOT / "outputs/reports/data_audit.json").write_text(json.dumps(inspection, indent=2))
    (ROOT / "outputs/reports/data_inspection.txt").write_text("HEAD\n" + raw.head().to_string() + "\nTAIL\n" + raw.tail().to_string() + "\n" + buf.getvalue() + raw.describe(include="all").to_string())
    df.to_csv(ROOT / "data/processed/placement_clean.csv", index=False)
    notes = {}
    fig, ax = plt.subplots(figsize=(8, 4))
    sns.countplot(data=df, x="status", ax=ax)
    ax.set(title="Historical placement outcomes", xlabel="Placement status", ylabel="Students")
    save_figure(fig, "placement_status")
    notes["placement_status"] = f"{(df.status == 'Placed').mean():.1%} of {len(df)} students were placed; this is the sample base rate."
    for col in ["gender", "workex", "degree_t", "specialisation"]:
        fig, ax = plt.subplots(figsize=(8, 4))
        sns.countplot(data=df, x=col, hue="status", ax=ax)
        ax.set(title=f"Placement outcomes by {col}", xlabel=col, ylabel="Students")
        save_figure(fig, col)
        rates = df.assign(placed=df.status.eq("Placed")).groupby(col).placed.agg(["mean", "count"])
        notes[col] = "Observed placement rates: " + "; ".join(f"{i}: {r['mean']:.1%} (n={int(r['count'])})" for i, r in rates.iterrows()) + ". Group sizes differ; this is not a causal effect."
    for col in NUMERIC:
        fig, ax = plt.subplots(figsize=(8, 4))
        sns.boxplot(data=df, x="status", y=col, ax=ax)
        ax.set(title=f"{col} by placement outcome", xlabel="Placement status", ylabel="Percentage")
        save_figure(fig, col)
        means = df.groupby("status")[col].mean()
        notes[col] = f"Mean {col}: placed {means['Placed']:.1f}%, not placed {means['Not Placed']:.1f}%. Distributions overlap; association does not establish causation."
    salary = df.loc[df.status.eq("Placed"), "salary"].dropna()
    fig, ax = plt.subplots(figsize=(8, 4))
    sns.histplot(salary, bins=20, ax=ax)
    ax.set(title="Salary among placed students", xlabel="Salary (dataset units)", ylabel="Students")
    save_figure(fig, "salary")
    notes["salary"] = f"Median salary {salary.median():,.0f}; mean {salary.mean():,.0f}; range {salary.min():,.0f}–{salary.max():,.0f}. The high upper tail can influence squared-error models. Currency and pay period are not encoded in the CSV."
    numeric = df[NUMERIC + ["salary"]].assign(placed=df.status.eq("Placed").astype(int))
    fig, ax = plt.subplots(figsize=(10, 7))
    sns.heatmap(numeric.corr(), annot=True, fmt=".2f", cmap="vlag", center=0, ax=ax)
    ax.set(title="Numeric correlations (pairwise available observations)", xlabel="Variable", ylabel="Variable")
    save_figure(fig, "correlation")
    corr = numeric.corr()["placed"].loc[NUMERIC].sort_values(key=abs, ascending=False)
    sal_corr = numeric.corr()["salary"].loc[NUMERIC].sort_values(key=abs, ascending=False)
    notes["correlation"] = f"Strongest academic association with placement: {corr.index[0]} (r={corr.iloc[0]:.3f}). Employability-test association: r={corr['etest_p']:.3f}. Largest numeric salary association: {sal_corr.index[0]} (r={sal_corr.iloc[0]:.3f}), among placed students only. Salary/placement correlation is undefined because observed salary rows are all placed."
    (ROOT / "outputs/reports/insights.json").write_text(json.dumps(notes, indent=2))
    return notes
