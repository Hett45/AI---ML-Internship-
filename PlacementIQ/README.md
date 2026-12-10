# PlacementIQ — Campus Placement Analytics & Prediction System

A complete educational internship project connecting exploratory data analysis, reproducible machine learning and a nine-page Streamlit dashboard. It examines historical associations, compares Logistic Regression with a constrained Decision Tree, and estimates salary using Linear Regression.

## Problem and objectives

Understand factors related to placement; explore academic and experience distributions; compare classification errors; estimate salary among placed students; provide transparent dataset-relative profile recommendations. This is not a hiring or rejection system.

## Dataset

[Factors Affecting Campus Placement / Campus Recruitment — Kaggle](https://www.kaggle.com/datasets/benroshan/factors-affecting-campus-placement), downloaded directly through the Kaggle public dataset API. The original CSV is preserved in `data/raw/Placement_Data_Full_Class.csv`. Exact schema, types, categories, nulls and duplicate checks are in `outputs/reports/data_audit.json`; head, tail, info and describe outputs are in `data_inspection.txt`.

215 rows and 15 original columns; 148 placed and 67 unplaced. Missing salary occurs only for unplaced students and is never filled. No columns are renamed. Gender is available for descriptive analysis but excluded from prediction. Salary outputs use dataset units because the CSV does not encode currency or period. The downloaded source archive is retained in `data/dataset.zip`.

## Features and stack

- Dashboard with computed statistics and annotated charts.
- Filterable and sortable dataset explorer with CSV export.
- EDA controls for features, chart types and student subgroups.
- Two placement classifiers with model probabilities, metrics, confusion matrices and reports.
- Conditional salary estimates with holdout error and baseline comparison.
- Quartile-based profile recommendations, insights and project documentation.

Python, NumPy, Pandas, Matplotlib, Seaborn, scikit-learn, Streamlit, Joblib, Jupyter and pytest. No separate backend or database.

## Structure

```text
PlacementIQ/
  app.py                     # navigation and page composition
  train.py                   # full reproducible experiment
  src/                       # loading, preprocessing, training, EDA, reporting, UI, advice
  utils/helpers.py           # trusted model loading and labels
  data/raw/                  # untouched source CSV
  data/processed/            # cleaned working copy
  models/                    # three fitted pipelines and fitted preprocessing
  notebooks/placement_analysis.ipynb
  outputs/charts/            # EDA, confusion matrices, importance, salary plots
  outputs/reports/           # audit, metrics, splits, predictions, insights
  tests/                     # data, model, rule and Streamlit flow checks
  .streamlit/config.toml
  requirements.txt
  requirements-lock.txt      # exact direct package versions from validation
  PROJECT_REPORT.md
```

## Install and launch (Windows PowerShell)

Python 3.11+ recommended; this project was executed with Python 3.14.

```powershell
cd PlacementIQ
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python train.py
.\.venv\Scripts\python -m streamlit run app.py
```

For this delivered workspace, `.venv` and trained models already exist, so the last command is sufficient. Open the local URL printed by Streamlit, normally http://localhost:8501. On macOS/Linux use `.venv/bin/python`. To match the tested direct versions, install `requirements-lock.txt`; retrain after dependency changes. The local environment reuses existing scientific packages via system-site-packages.

```powershell
.\.venv\Scripts\python -m pytest -q
.\.venv\Scripts\python -m jupyter notebook notebooks/placement_analysis.ipynb
```

The notebook can also be opened in VS Code using the project interpreter. Its saved outputs come from execution, not hand-entered examples.

## Models and evaluation

Each model includes its own ColumnTransformer, StandardScaler and OneHotEncoder. Preprocessing fits on training rows only. Both classifiers share a stratified 80/20 split with seed 42 (172 train, 43 test). Salary uses a separate placed-only split (118 train, 30 test). No hyperparameter search against the test set. Persisted models remain fitted to training rows, matching the reported evaluation.

Logistic Regression uses max_iter=2000. Decision Tree uses max_depth=4 and min_samples_leaf=5. Salary Linear Regression uses six predictors and is compared with a training-mean baseline. `preprocessing.pkl` is the logistic transformer for inspection; inference loads the complete pipelines. Load only trusted local Joblib files.

Classification: accuracy, precision, recall, F1, confusion matrices and classification reports. Regression: MAE, MSE, RMSE and R². Exact executed results and row split indices are in `outputs/reports/metrics.json`; the report is regenerated by training. Accuracy alone hides different error types and class imbalance.

## Screenshots

Presentation screenshot placeholders: capture Home Dashboard, Placement Predictor and Model Performance after launch. All analysis figures are already available in `outputs/charts/` and embedded in the project report.

## Limitations and future work

Small historical sample; limited predictors; no external validation, probability calibration or fairness certification. Salary relationships are weak and the MAE does not outperform the simple baseline on this split. Employer, role, city, market conditions, negotiation and unrecorded skills are absent. Correlation and tree importance do not establish causation. Excluding gender does not remove possible proxies. Profiles outside training ranges trigger warnings; predictions remain estimates.

Future work: collect representative data and measured coding scores, internship counts, projects, certifications and communication assessments. Consider resume analysis, skill-gap analysis, company-specific models, explainability, repeated validation and improved salary models only when suitable data exists.

**Disclaimer:** educational historical-pattern analysis only. No guaranteed placement, no guaranteed salary, and no automated hiring or rejection decisions.

## Executed holdout results

| Model | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| Logistic Regression | 0.8605 | 0.9286 | 0.8667 | 0.8966 |
| Decision Tree | 0.6977 | 0.7429 | 0.8667 | 0.8000 |

Salary MAE: 66,466.52; RMSE: 91,670.15; R²: 0.0060. See `outputs/reports/VALIDATION.md` for verification details.

## Responsive interface

Graphite surfaces, lime accents and system sans-serif fonts. Navigation uses plain-language labels and includes a help panel. The dashboard separates charts into tabs and presents placement rates as percentages. Prediction pages explain the three-step workflow, define academic abbreviations and display an animated status indicator during real computation without artificial delays. Submitted profiles persist and can be downloaded.

Layout rules target phone widths below 640px, tablet widths below 1024px and larger monitors. Cards and form columns stack on phones, controls have 44px touch targets, and reduced-motion preferences disable transitions and animation. On phones, open the top-left sidebar menu to navigate. The one-click launcher serves this computer only; accessing the app from another physical device requires separate network hosting configuration.

Seven automated workflow tests pass. Full browser/device visual verification could not be completed because the browser automation runtime failed to initialize. Responsive CSS is implemented, but universal device compatibility is not claimed. An upstream Seaborn pending-deprecation warning remains non-blocking.
