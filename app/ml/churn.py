from pathlib import Path
import joblib
import pandas as pd
import shap

ROOT = Path(__file__).resolve().parents[2]
model, columns = joblib.load(ROOT / "models" / "churn_model.pkl")
explainer = shap.TreeExplainer(model)

def _prepare(df):
    df = df.copy()
    for c in ["SeniorCitizen", "tenure", "MonthlyCharges", "TotalCharges"]:
        if c in df:
            df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0)
    return pd.get_dummies(df).reindex(columns=columns, fill_value=0).astype(float)

def _by_field(X):
    values = pd.DataFrame(explainer.shap_values(X), columns=columns)
    return values.T.groupby(lambda name: name.split("_")[0]).sum().T

def predict(customer):
    X = _prepare(pd.DataFrame([customer]))
    score = float(model.predict_proba(X)[0, 1])
    effects = _by_field(X).iloc[0]
    top = effects.abs().sort_values(ascending=False).head(3).index
    reasons = [f"{f} ({customer.get(f, 'unknown')}) "
               f"{'raises' if effects[f] > 0 else 'lowers'} the risk" for f in top]
    return score, reasons

def overall_factors():
    df = pd.read_csv(ROOT / "data" / "telco.csv")
    means = _by_field(_prepare(df)).abs().mean()
    return means.sort_values(ascending=False).head(8).to_dict()