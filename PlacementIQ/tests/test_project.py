import hashlib
import zipfile
import numpy as np
import pandas as pd
import pytest
from src.data_loader import load_data, ROOT, RAW, COLUMNS, FEATURES, SALARY_FEATURES, NUMERIC
from src.recommendations import analyze_profile
from utils.helpers import load_model, load_results

def test_dataset_and_original():
    df = load_data()
    assert list(df.columns) == COLUMNS
    assert len(df) > 0
    assert df.loc[df.status.eq("Not Placed"), "salary"].isna().all()
    with zipfile.ZipFile(ROOT / "data/dataset.zip") as source:
        assert source.read("Placement_Data_Full_Class.csv") == RAW.read_bytes()
    assert hashlib.sha256(RAW.read_bytes()).hexdigest() == load_results()["raw_sha256"]

@pytest.mark.parametrize("name", ["logistic_regression", "decision_tree"])
def test_classifier_and_training_only_scaler(name):
    df = load_data()
    model = load_model(name)
    profile = df[FEATURES].iloc[:3]
    assert set(model.predict(profile)) <= {0, 1}
    probabilities = model.predict_proba(profile)
    assert np.isfinite(probabilities).all()
    assert np.allclose(probabilities.sum(axis=1), 1)
    split = load_results()["classification_split"]
    assert not set(split["train_rows"]) & set(split["test_rows"])
    scaler = model.named_steps["preprocessing"].named_transformers_["numeric"]
    np.testing.assert_allclose(scaler.mean_, df.loc[split["train_rows"], NUMERIC].mean())
    profile.loc[profile.index[0], "degree_t"] = "Unseen category"
    assert len(model.predict(profile)) == 3

def test_regression_and_metrics():
    df = load_data()
    predictions = load_model("salary_regression").predict(df.loc[df.status.eq("Placed"), SALARY_FEATURES].head())
    assert np.isfinite(predictions).all()
    assert (predictions > 0).all()
    from src.evaluation import regression_metrics
    saved = pd.read_csv(ROOT / "outputs/reports/salary_predictions.csv")
    recomputed = regression_metrics(saved.actual, saved.predicted)
    for name, value in recomputed.items():
        assert value == pytest.approx(load_results()["regression"][name])

def test_recommendations():
    df = load_data()
    low = df.iloc[0].copy()
    low["degree_p"] = 0
    low["workex"] = "No"
    result = analyze_profile(low, df)
    assert any("degree_p" in s for s in result["Areas to Improve"])
    assert any("internship" in s for s in result["Areas to Improve"])
    low["degree_p"] = 100
    assert any("degree_p" in s for s in analyze_profile(low, df)["Strong Areas"])

def test_app_all_pages_and_forms():
    from streamlit.testing.v1 import AppTest
    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=30).run()
    assert not app.exception
    pages = ["Home / Dashboard", "Dataset Explorer", "EDA", "Placement Predictor", "Salary Predictor", "Model Performance", "Student Profile Analysis", "Project Insights", "About Project"]
    for page in pages:
        app.sidebar.radio[0].set_value(page).run()
        assert not app.exception, page
        if page in ["Placement Predictor", "Salary Predictor", "Student Profile Analysis"]:
            app.button[0].click().run()
            assert not app.exception, page
            if page == "Placement Predictor":
                assert len(app.metric) == 2
                app.selectbox[0].set_value("Decision Tree").run()
                app.button[0].click().run()
                assert not app.exception
            elif page == "Salary Predictor":
                assert len(app.metric) == 3
        if page == "Dataset Explorer":
            app.multiselect[0].set_value([]).run()
            assert not app.exception
        if page == "EDA":
            for chart in ["Boxplot", "Scatterplot"]:
                app.selectbox[1].set_value(chart).run()
                assert not app.exception
            app.selectbox[0].set_value("degree_t").run()
            assert not app.exception


def test_dashboard_shortcut_and_saved_prediction():
    from streamlit.testing.v1 import AppTest
    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=30).run()
    app.button[1].click().run()
    assert app.sidebar.radio[0].value == "Placement Predictor"
    app.button[0].click().run()
    assert len(app.metric) == 2
    app.selectbox[0].set_value("Decision Tree").run()
    assert len(app.metric) == 2
    assert not app.exception


def test_stale_design_module_recovers():
    """Reproduce an existing server retaining the design API from before an update."""
    import src.design as design
    from streamlit.testing.v1 import AppTest
    del design.steps
    del design.analyzing
    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=30).run()
    assert not app.exception
    assert callable(design.steps)
    assert callable(design.analyzing)
    app.sidebar.radio[0].set_value("Placement Predictor").run()
    app.button[0].click().run()
    assert not app.exception
    assert len(app.metric) == 2
