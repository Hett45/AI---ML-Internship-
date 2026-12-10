import joblib
from sklearn.linear_model import LinearRegression
from sklearn.dummy import DummyRegressor
from sklearn.model_selection import train_test_split
from .data_loader import SALARY_FEATURES, ROOT
from .preprocessing import make_pipeline
from .evaluation import regression_metrics

def train_regression(df):
    placed = df.loc[(df.status == "Placed") & df.salary.notna() & (df.salary > 0)]
    X_train, X_test, y_train, y_test = train_test_split(placed[SALARY_FEATURES], placed.salary, test_size=.2, random_state=42)
    model = make_pipeline(LinearRegression(), SALARY_FEATURES).fit(X_train, y_train)
    pred = model.predict(X_test)
    metrics = regression_metrics(y_test, pred)
    baseline = DummyRegressor(strategy="mean").fit(X_train, y_train)
    metrics["baseline"] = regression_metrics(y_test, baseline.predict(X_test))
    metrics["train_size"], metrics["test_size"] = len(X_train), len(X_test)
    joblib.dump(model, ROOT / "models/salary_regression.pkl")
    return metrics, y_test, pred, {"train_rows": X_train.index.tolist(), "test_rows": X_test.index.tolist()}
