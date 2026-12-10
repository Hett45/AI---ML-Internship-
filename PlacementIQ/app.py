"""PlacementIQ Streamlit entrypoint; saved artifacts only, no training at runtime."""
import json
import numpy as np
import pandas as pd
import streamlit as st
from src.data_loader import load_data, ROOT, FEATURES, NUMERIC, CATEGORICAL, SALARY_FEATURES
from src.recommendations import analyze_profile
from src.ui import profile_form, filter_data, chart, range_warning, exploratory_chart
from utils.helpers import load_results, load_model, LABELS

st.set_page_config(page_title="PlacementIQ", page_icon="◈", layout="wide")
# Streamlit may retain imported modules across script reruns after an update.
# Reload this stateless presentation module before binding its public functions.
import importlib
import src.design as design
importlib.invalidate_caches()
design = importlib.reload(design)
apply_design, hero, section = design.apply_design, design.hero, design.section
steps, analyzing = design.steps, design.analyzing
apply_design()

@st.cache_data
def dataset():
    return load_data()

@st.cache_resource
def model(name):
    try:
        return load_model(name)
    except (OSError, ValueError, ImportError, EOFError) as exc:
        st.error("The saved model could not be opened. Regenerate the model files with train.py, then restart the app.")
        with st.expander("Technical details"):
            st.code(str(exc))
        st.stop()

try:
    df = dataset()
except (FileNotFoundError, ValueError) as exc:
    st.error(f"Dataset unavailable or invalid: {exc}")
    st.stop()
required = [ROOT / f"models/{name}.pkl" for name in ["logistic_regression", "decision_tree", "salary_regression"]]
required += [ROOT / f"outputs/reports/{name}.json" for name in ["metrics", "insights"]]
required += [ROOT / "outputs/reports" / name for name in ["model_comparison.csv", "feature_importance.csv", "data_audit.json"]]
required += [ROOT / "PROJECT_REPORT.md"]
if not all(path.exists() for path in required):
    st.error("Analysis or model artifacts are missing. From the PlacementIQ folder run: python train.py, then restart Streamlit.")
    st.stop()
try:
    results = load_results()
    notes = json.loads((ROOT / "outputs/reports/insights.json").read_text())
except (OSError, json.JSONDecodeError):
    st.error("The analysis reports are unreadable. Regenerate them with train.py, then reopen the app.")
    st.stop()
pages = ["Home / Dashboard", "Dataset Explorer", "EDA", "Placement Predictor", "Salary Predictor", "Model Performance", "Student Profile Analysis", "Project Insights", "About Project"]
with st.sidebar:
    st.markdown('<div class="brand">Placement<span>IQ.</span></div><div class="eyebrow">Campus placement analytics</div>', unsafe_allow_html=True)
    page = st.radio("Go to", pages, key="navigation", format_func=lambda x: {"Home / Dashboard":"Overview", "EDA":"Explore charts", "Model Performance":"Model accuracy", "Student Profile Analysis":"Profile feedback"}.get(x, x))
    with st.expander("Need help?"):
        st.write("Start with Overview. Use Placement Predictor for a student estimate, Explore charts to understand the data, or Model accuracy to check reliability. On a phone, use the top-left menu to switch tools.")
    st.divider()
    st.caption("Educational use only. Not a hiring or rejection system.")
st.title("Dashboard" if page == pages[0] else page)
st.caption({pages[0]: "Overview of the dataset and your analysis tools.", pages[1]: "Find, filter and download student records.", pages[2]: "Select a measure to see how outcomes differ.", pages[3]: "Enter a student profile to estimate placement likelihood.", pages[4]: "Explore a salary estimate for a hypothetical placed student.", pages[5]: "See how often each model was correct on unseen students.", pages[6]: "Compare your profile with the dataset and find areas to develop.", pages[7]: "Read the main findings in plain language.", pages[8]: "Dataset, methodology and project information."}[page])

if page == pages[0]:
    hero()
    section("01 / The cohort at a glance")
    placed = df.status.eq("Placed")
    salary = df.loc[placed, "salary"].dropna()
    values = [("Total students", len(df)), ("Placement rate", f"{placed.mean():.1%}"), ("Placed", int(placed.sum())), ("Not placed", int((~placed).sum())), ("Average salary", f"{salary.mean():,.0f}"), ("Median salary", f"{salary.median():,.0f}")]
    for col, (label, value) in zip(st.columns(3), values[:3]):
        col.metric(label, value)
    for col, (label, value) in zip(st.columns(3), values[3:]):
        col.metric(label, value)
    st.caption("Salary statistics cover placed students only, in original dataset units; the CSV does not encode currency or pay period.")
    section("02 / Choose your next step")
    def navigate(destination):
        st.session_state.navigation = destination
    for column, title, description, destination in zip(st.columns(3),
            ["Explore the cohort →", "Test a student profile →", "Review the evidence →"],
            ["Filter records and discover patterns.", "Compare predictions with historical outcomes.", "Inspect errors, tradeoffs and model limitations."],
            [pages[1], pages[3], pages[5]]):
        with column:
            st.button(title, on_click=navigate, args=(destination,), width="stretch")
            st.caption(description)
    section("03 / Compare the cohort")
    group = st.selectbox("Break down placement rates by", ["workex", "specialisation", "degree_t", "gender"], format_func=lambda x: {"workex":"Work experience", "specialisation":"Specialisation", "degree_t":"Degree type", "gender":"Gender"}[x])
    cohort = df.assign(placed=placed).groupby(group).placed.agg(["mean", "count"])
    st.bar_chart((cohort["mean"] * 100).rename("Placement rate (%)"), color="#B7A1FF", horizontal=True)
    st.caption("Rates are percentages. Group sizes differ; these are associations, not causal effects.")
    with st.expander("View group sizes and exact rates"):
        st.dataframe(cohort.rename(columns={"mean":"Placement rate", "count":"Students"}))
    section("04 / A closer look")
    overview_tabs = st.tabs(["Placement outcomes", "Salary distribution", "Degree & specialisation"])
    with overview_tabs[0]: chart("placement_status", notes)
    with overview_tabs[1]: chart("salary", notes)
    with overview_tabs[2]:
        for col, name in zip(st.columns(2), ["degree_t", "specialisation"]):
            with col: chart(name, notes)

elif page == pages[1]:
    with st.expander("Filter records", expanded=True):
        filtered = filter_data(df, "explorer")
    sort = st.selectbox("Sort column", list(df.columns))
    ascending = st.checkbox("Ascending", value=True)
    filtered = filtered.sort_values(sort, ascending=ascending)
    st.caption(f"Showing {len(filtered)} of {len(df)} students")
    st.dataframe(filtered, hide_index=True, width="stretch")
    st.download_button("Download filtered CSV", filtered.to_csv(index=False), "placement_filtered.csv", "text/csv")
    if len(filtered):
        with st.expander("Summary statistics explained"):
            st.caption("Count = available values; mean = average; 50% = median; min/max = observed range.")
            st.dataframe(filtered.describe(include="all"), width="stretch")
    else:
        st.info("No students match your filters. Select at least one option in each filter to see records.")
    with st.expander("Schema and quality audit"):
        st.json(json.loads((ROOT / "outputs/reports/data_audit.json").read_text()))

elif page == pages[2]:
    with st.expander("Explore a subgroup", expanded=True):
        filtered = filter_data(df, "eda")
    feature = st.selectbox("Feature", NUMERIC + CATEGORICAL + ["gender", "salary"], format_func=lambda x: LABELS.get(x, x.title()))
    numeric = feature in NUMERIC + ["salary"]
    kind = st.selectbox("Chart type", ["Histogram", "Boxplot", "Scatterplot"] if numeric else ["Countplot"])
    other = st.selectbox("Y-axis", NUMERIC + ["salary"]) if kind == "Scatterplot" else None
    plot_data = filtered.dropna(subset=[feature] + ([other] if other else []))
    if plot_data.empty:
        st.warning("No observed values match these filters. Broaden the selection.")
    else:
        with analyzing("Preparing your chart"):
            exploratory_chart(plot_data, feature, kind, other)
        if numeric:
            means = plot_data.groupby("status")[feature].mean()
            st.caption("Selected sample means: " + "; ".join(f"{k}: {v:,.2f}" for k, v in means.items()) + ". Differences describe this subgroup, not causal effects.")
        else:
            rates = plot_data.assign(placed=plot_data.status.eq("Placed")).groupby(feature).placed.agg(["mean", "count"])
            st.dataframe(rates.rename(columns={"mean": "Placement rate", "count": "Students"}))
            st.caption("Compare rates and group sizes together. Small groups may be unstable; no causal effect is established.")
    with st.expander("Complete annotated EDA gallery"):
        for name in notes: chart(name, notes)

elif page in [pages[3], pages[4], pages[6]]:
    salary_page = page == pages[4]
    reference = df[df.status.eq("Placed")] if salary_page else df
    fields = SALARY_FEATURES if salary_page else FEATURES
    if salary_page:
        st.warning("Salary estimates have weak predictive value on this holdout. Review the error alongside any estimate.")
        st.info("Conditional estimate for a hypothetical profile comparable to historically placed students. This does not estimate placement likelihood.")
    selected = st.selectbox("Classifier", ["Logistic Regression", "Decision Tree"]) if page == pages[3] else None
    steps()
    profile, submitted = profile_form(reference, page, fields)
    if submitted:
        st.session_state[f"saved_{page}"] = profile
    if f"saved_{page}" in st.session_state:
        profile = st.session_state[f"saved_{page}"]
        st.caption("Showing the last submitted profile. Submit again to apply input changes.")
        st.download_button("Download analyzed profile", profile.to_csv(index=False), "placementiq_profile.csv", "text/csv")
        split = results["salary_split" if salary_page else "classification_split"]
        range_warning(profile, df.loc[split["train_rows"]])
        if page == pages[3]:
            with analyzing("Calculating placement likelihood"):
                estimator = model("logistic_regression" if selected == "Logistic Regression" else "decision_tree")
                pred = int(estimator.predict(profile)[0])
                probability = estimator.predict_proba(profile)[0, list(estimator.classes_).index(1)]
            a, b = st.columns(2)
            a.metric("Predicted class", "Likely Placed" if pred else "Likely Not Placed")
            b.metric("Placement probability", f"{probability:.1%}")
            st.write(f"Model: {selected}")
            st.info("This is an educational model prediction based on historical dataset patterns.")
            st.caption("Probabilities are uncalibrated model estimates, not guaranteed confidence.")
        elif salary_page:
            with analyzing("Estimating salary"):
                estimate = float(model("salary_regression").predict(profile)[0])
            r = results["regression"]
            for col, label, value in zip(st.columns(3), ["Estimated salary", "Holdout MAE", "Holdout R²"], [f"{estimate:,.0f}", f"{r['MAE']:,.0f}", f"{r['R2']:.3f}"]):
                col.metric(label, value)
            st.write("Model: Linear Regression · Salary in dataset units")
            if estimate <= 0 or not reference.salary.min() <= estimate <= reference.salary.max():
                st.warning("Estimate is outside the observed salary range and should not be treated as a plausible salary quote. It has not been clipped or replaced.")
            st.warning("This estimate is based only on historical dataset relationships and is not a real-world salary guarantee.")
            st.caption(f"Mean-only baseline MAE: {r['baseline']['MAE']:,.0f}. Employer, role, city, market conditions, negotiation and many skills are absent.")
        else:
            st.info("Rule-based analysis using dataset quartiles; this is not another ML model.")
            with analyzing("Comparing your profile with the dataset"):
                feedback = analyze_profile(profile.iloc[0], df)
            for title, items in feedback.items():
                st.subheader(title)
                for item in items or ["No specific areas identified by these simple rules."]:
                    st.write("• " + item)

elif page == pages[5]:
    comparison = pd.read_csv(ROOT / "outputs/reports/model_comparison.csv")
    st.dataframe(comparison, hide_index=True, width="stretch")
    winner = comparison.loc[comparison["F1-score"].idxmax(), "Model"]
    st.info(f"{winner} has the highest holdout F1 on this split. Rankings may change with a different small sample.")
    st.write("Accuracy: overall correct fraction. Precision: actual placed among predicted placed. Recall: identified placed among actual placed. F1: balance of precision and recall. Positive class = Placed.")
    st.caption("Training/test accuracy gaps can suggest overfitting, but one split is insufficient to establish it. No holdout-driven tuning was performed.")
    for name, result in results["classification"].items():
        with st.expander(name, expanded=True):
            chart(name.lower().replace(" ", "_") + "_confusion")
            st.dataframe(pd.DataFrame(result["report"]).T)
    st.write("TN: correctly not placed; TP: correctly placed; FP: predicted placed but actually not placed (false reassurance); FN: predicted not placed but actually placed (potential discouragement). Recall and precision expose different errors; accuracy alone hides these tradeoffs.")
    chart("feature_importance")
    st.caption("Impurity importance describes this tree; it does not establish causation or stable feature relevance.")
    st.subheader("Salary regression")
    st.json(results["regression"])
    chart("salary_actual_predicted")
    chart("salary_residuals")
    st.caption("Distance from the diagonal indicates salary error. Residuals show error direction and spread; large errors limit practical usefulness.")

elif page == pages[7]:
    for name, note in notes.items():
        st.subheader(name.replace("_", " ").title())
        st.write(note)
    imp = pd.read_csv(ROOT / "outputs/reports/feature_importance.csv")
    st.subheader("Leading tree features")
    st.dataframe(imp.head(5), hide_index=True)
    st.caption("Model importance does not imply causation. Small sample and subgroup differences limit generalization.")
else:
    st.markdown("""### An internship project grounded in evidence
PlacementIQ connects Python data analysis to reproducible machine learning and an interactive Streamlit dashboard.

**Stack:** Python · NumPy · Pandas · Matplotlib · Seaborn · scikit-learn · Streamlit · Joblib · Jupyter.

**Dataset:** [Factors Affecting Campus Placement — Kaggle](https://www.kaggle.com/datasets/benroshan/factors-affecting-campus-placement).

**Method:** training-only preprocessing; stratified classification holdout; separate placed-only salary regression; fixed seed 42. Gender is descriptive only. No fabricated features or salary imputation.

**Limitations:** small historical sample, missing contextual factors, no external validation, uncalibrated probabilities and approximate salary estimates. Excluding gender does not establish fairness. Correlation does not imply causation.

**Future scope:** larger representative data, measured coding and communication scores, internships, certifications, projects, fairness assessment and improved salary models. These features are not implemented without data.

**Educational use only. Never use this tool to automate hiring or rejection.**
""")
    st.download_button("Download project report", (ROOT / "PROJECT_REPORT.md").read_text(encoding="utf-8"), "PROJECT_REPORT.md", "text/markdown")
