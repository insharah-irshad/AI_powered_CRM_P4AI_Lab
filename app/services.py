"""The only file that touches the database. Run load_data.py once first."""
import sqlite3
from contextlib import closing
from datetime import date
from pathlib import Path
import pandas as pd
from ml import churn, tickets, actions

DB = Path(__file__).resolve().parents[1] / "data" / "crm.db"

def _query(sql, params=()):
    with closing(sqlite3.connect(DB)) as con:
        return pd.read_sql_query(sql, con, params=params)

def _execute(sql, params=()):
    with closing(sqlite3.connect(DB)) as con, con:
        con.execute(sql, params)

def _columns():
    return list(_query("SELECT * FROM customers LIMIT 0").columns)

def _customer(customerID):
    rows = _query("SELECT * FROM customers WHERE customerID = ?", (customerID,))
    return rows.to_dict("records")[0] if len(rows) else None

def get_customers():
    return _query("SELECT * FROM customers")   # risk is stored in the table

def _risk(customer):
    """Score a full customer row (all Telco columns)."""
    row = {k: v for k, v in customer.items() if k != "risk"}
    return churn.predict(row)

def add_customer(data):
    if _customer(data["customerID"]):
        raise ValueError("A customer with this ID already exists.")
    row = {k: v for k, v in data.items() if k in _columns()}
    row["risk"] = _risk(row)[0]
    names = ", ".join(f'"{k}"' for k in row)
    marks = ", ".join("?" for _ in row)
    _execute(f"INSERT INTO customers ({names}) VALUES ({marks})", tuple(row.values()))

def update_customer(customerID, data):
    row = {k: v for k, v in data.items() if k in _columns() and k not in ("customerID", "risk")}
    customer = _customer(customerID)
    if row and customer:
        row["risk"] = _risk({**customer, **row})[0]
        sets = ", ".join(f'"{k}" = ?' for k in row)
        _execute(f"UPDATE customers SET {sets} WHERE customerID = ?",
                 (*row.values(), customerID))

def predict_churn(customerID):
    customer = _customer(customerID)
    if customer is None:
        return None, []
    return _risk(customer)

def get_overall_factors():
    return churn.overall_factors()

def get_tickets():
    return _query("SELECT * FROM tickets")

def add_ticket(customerID, text):
    result = tickets.analyze_ticket(text)
    _execute("INSERT INTO tickets (customerID, text, category, sentiment, priority,"
             " status, created_at) VALUES (?, ?, ?, ?, ?, 'open', ?)",
             (customerID, text, result["category"], result["sentiment"],
              result["priority"], str(date.today())))
    return result

def close_ticket(ticket_id):
    _execute("UPDATE tickets SET status = 'closed' WHERE id = ?", (int(ticket_id),))

def get_history(customerID):
    return _query("SELECT customerID, type, note, created_at FROM interactions"
                  " WHERE customerID = ?", (customerID,))

def add_interaction(customerID, type, note):
    _execute("INSERT INTO interactions (customerID, type, note, created_at)"
             " VALUES (?, ?, ?, ?)", (customerID, type, note, str(date.today())))

def get_actions(customerID):
    score = predict_churn(customerID)[0]
    if score is None:
        return []
    mine = _query("SELECT * FROM tickets WHERE customerID = ?", (customerID,))
    return actions.suggest_actions(score, mine.to_dict("records"))
