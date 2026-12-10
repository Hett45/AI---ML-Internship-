import json
import joblib
from src.data_loader import ROOT

def load_results():
    return json.loads((ROOT / "outputs/reports/metrics.json").read_text())

def load_model(name):
    # Load only trusted artifacts produced locally by train.py.
    return joblib.load(ROOT / "models" / f"{name}.pkl")

LABELS = {"ssc_p": "SSC percentage", "hsc_p": "HSC percentage", "degree_p": "Degree percentage",
    "etest_p": "Employability test percentage", "mba_p": "MBA percentage", "ssc_b": "SSC board",
    "hsc_b": "HSC board", "hsc_s": "HSC stream", "degree_t": "Degree type", "workex": "Work experience",
    "specialisation": "MBA specialisation"}
