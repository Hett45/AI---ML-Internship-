import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from .data_loader import FEATURES, ROOT
from .preprocessing import make_pipeline
from .evaluation import classification_metrics

def train_classification(df):
    X = df[FEATURES]
    y = df.status.map({"Not Placed": 0, "Placed": 1})
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2, random_state=42, stratify=y)
    results, fitted = {}, {}
    for name, filename, estimator in [
        ("Logistic Regression", "logistic_regression", LogisticRegression(max_iter=2000, random_state=42)),
        ("Decision Tree", "decision_tree", DecisionTreeClassifier(max_depth=4, min_samples_leaf=5, random_state=42))]:
        model = make_pipeline(estimator, FEATURES).fit(X_train, y_train)
        result = classification_metrics(y_test, model.predict(X_test))
        result["train_accuracy"] = float(model.score(X_train, y_train))
        result["train_size"], result["test_size"] = len(X_train), len(X_test)
        results[name], fitted[name] = result, model
        joblib.dump(model, ROOT / f"models/{filename}.pkl")
    joblib.dump(fitted["Logistic Regression"].named_steps["preprocessing"], ROOT / "models/preprocessing.pkl")
    split = {"train_rows": X_train.index.tolist(), "test_rows": X_test.index.tolist()}
    return results, fitted, split
