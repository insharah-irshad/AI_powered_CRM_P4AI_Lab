# Insharah: lead, churn model, database

## Tue: setup and data
- [ ] Create repo, folders, `.gitignore`, `requirements.txt`
- [ ] Commit all placeholders from architecture.md plus Ashweena's starter `app.py`
- [ ] Download Telco CSV as `data/telco.csv`
- [ ] `TotalCharges` = `pd.to_numeric(errors="coerce")`, fill blanks with 0

## Wed: models (`notebooks/train_model.ipynb`)
- [ ] X = drop `customerID`, `Churn`; `pd.get_dummies`. y = Churn == "Yes"
- [ ] Stratified 80/20 split, `random_state=42`
- [ ] Compare Logistic Regression (with scaling), Random Forest, XGBoost
- [ ] Record precision, recall, F1, ROC-AUC
- [ ] Do not use `num_complaints` in this model

## Thu: explain and save
- [ ] `shap.TreeExplainer(model)`; take top 3 by size per customer
- [ ] Positive value = "raises the risk", negative = "lowers the risk"
- [ ] `joblib.dump((model, list(X.columns)), "../models/churn_model.pkl")`
- [ ] In `churn.py`, apply `get_dummies` then `reindex(columns=saved_columns, fill_value=0)`
- [ ] Keep `predict` and `overall_factors` outputs as in architecture.md

## Fri: database
- [ ] `load_data.py` creates the 3 tables, loads customers with a stored `risk`
- [ ] Load tickets from `tickets.csv` through `analyze_ticket`, random customers, dates in last 90 days, mostly closed
- [ ] Add a few sample purchases and calls
- [ ] Replace lists in `services.py` with SQL; use `?` parameters
- [ ] Join and test everything

## Sat and Sun
- [ ] Fix bugs, write model and SHAP sections, rehearse

## Done when
Demo script works on a fresh clone after running `python load_data.py`.
