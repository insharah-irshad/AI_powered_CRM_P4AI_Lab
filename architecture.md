# Architecture (the team contract)

    app.py  ->  services.py  ->  ml/churn.py, ml/tickets.py, ml/actions.py
                             ->  data/crm.db

## Folders and owners
| Path | Owner |
|---|---|
| app/app.py | Ashweena |
| app/services.py, app/ml/churn.py | Insharah |
| app/ml/tickets.py, app/ml/actions.py | Aiman |
| notebooks/train_model.ipynb, load_data.py | Insharah |
| data/tickets.csv | Aiman |
| data/telco.csv, models/, requirements.txt | Insharah |

`app.py` imports only `services`. Only `services.py` touches the database.

## Database
- **customers:** all Telco columns, key `customerID`
- **tickets:** `id, customerID, text, category, sentiment, priority, status (open/closed), created_at`
- **interactions:** `id, customerID, type (purchase/call), note, created_at`

Dates are text, `YYYY-MM-DD`. All labels are lowercase. Risk level: high >= 0.6, medium >= 0.3, else low.

## Day 1: Insharah commits these placeholders
They return fake data, so everyone can work at once. Each owner later replaces the inside of their functions. **Never change names, inputs or outputs without telling the team.**

`app/ml/__init__.py` is an empty file.

`app/ml/churn.py`
```python
def predict(customer):          # customer: dict of Telco columns
    return 0.78, ["Short contract raises the risk",
                  "High monthly charges raise the risk",
                  "No tech support raises the risk"]

def overall_factors():
    return {"Contract": 0.40, "Tenure": 0.30, "Monthly charges": 0.20}
```

`app/ml/tickets.py`
```python
def analyze_ticket(text):
    return {"category": "billing", "sentiment": "negative", "priority": "high"}
```

`app/ml/actions.py`
```python
def suggest_actions(score, tickets):   # tickets: list of dicts
    return ["Call the customer", "Resolve open complaints first"]
```

`app/services.py`
```python
import pandas as pd
from ml import churn, tickets, actions

_customers = [{"customerID": "C001", "tenure": 2, "Contract": "Month-to-month",
               "MonthlyCharges": 90.0, "risk": 0.78}]
_tickets = []
_history = []

def get_customers():
    return pd.DataFrame(_customers)

def add_customer(data):
    _customers.append({**data, "risk": churn.predict(data)[0]})

def update_customer(customerID, data):
    for c in _customers:
        if c["customerID"] == customerID:
            c.update(data)

def predict_churn(customerID):
    return churn.predict({"customerID": customerID})

def get_overall_factors():
    return churn.overall_factors()

def get_tickets():
    cols = ["id", "customerID", "text", "category", "sentiment",
            "priority", "status", "created_at"]
    return pd.DataFrame(_tickets, columns=cols)

def add_ticket(customerID, text):
    result = tickets.analyze_ticket(text)
    _tickets.append({"id": len(_tickets) + 1, "customerID": customerID,
                     "text": text, "status": "open",
                     "created_at": str(pd.Timestamp.today().date()), **result})
    return result

def close_ticket(ticket_id):
    for t in _tickets:
        if t["id"] == ticket_id:
            t["status"] = "closed"

def get_history(customerID):
    rows = [h for h in _history if h["customerID"] == customerID]
    return pd.DataFrame(rows, columns=["customerID", "type", "note", "created_at"])

def add_interaction(customerID, type, note):
    _history.append({"customerID": customerID, "type": type, "note": note,
                     "created_at": str(pd.Timestamp.today().date())})

def get_actions(customerID):
    t = get_tickets()
    mine = t[t["customerID"] == customerID].to_dict("records")
    return actions.suggest_actions(predict_churn(customerID)[0], mine)
```

Placeholder data is lost on restart. That is expected until the database is connected.

## Git rules
1. Edit only your own files. To change another's file, ask the owner.
2. Before pushing: `git add <your files>`, `git commit -m "message"`, `git pull --rebase`, `git push`.
3. Push only code that runs.
4. `.gitignore`: `venv/`, `__pycache__/`, `data/crm.db`.
