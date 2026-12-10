"""Validate the original schema and preserve structural salary missingness."""
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/Placement_Data_Full_Class.csv"
COLUMNS = "sl_no gender ssc_p ssc_b hsc_p hsc_b hsc_s degree_p degree_t workex etest_p specialisation mba_p status salary".split()
NUMERIC = ["ssc_p", "hsc_p", "degree_p", "etest_p", "mba_p"]
CATEGORICAL = ["ssc_b", "hsc_b", "hsc_s", "degree_t", "workex", "specialisation"]
FEATURES = NUMERIC + CATEGORICAL
SALARY_FEATURES = ["degree_p", "etest_p", "mba_p", "degree_t", "workex", "specialisation"]
def load_data(path=RAW):
    df = pd.read_csv(path)
    if list(df.columns) != COLUMNS:
        raise ValueError(f"Unexpected schema: {list(df.columns)}")
    for col in NUMERIC + ["salary", "sl_no"]:
        df[col] = pd.to_numeric(df[col], errors="raise")
    if df[FEATURES + ["status"]].isna().any().any():
        raise ValueError("Missing predictors or status require review.")
    if not df.status.isin(["Placed", "Not Placed"]).all():
        raise ValueError("Unknown status")
    if not df[NUMERIC].apply(lambda s: s.between(0, 100)).all().all():
        raise ValueError("Percentage outside 0–100")
    if (df.salary.dropna() <= 0).any():
        raise ValueError("Nonpositive salary")
    return df.drop_duplicates().copy()
