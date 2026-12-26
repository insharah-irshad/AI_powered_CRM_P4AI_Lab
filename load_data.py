"""Create data/crm.db. Running it again resets all saved data."""
import random
import sqlite3
import sys
from datetime import date, timedelta
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "app"))
from ml import churn
from ml.tickets import analyze_ticket

def main():
    random.seed(42)
    customers = pd.read_csv(ROOT / "data" / "telco.csv")
    customers["TotalCharges"] = pd.to_numeric(customers["TotalCharges"],
                                              errors="coerce").fillna(0)
    # score all rows at once: calling churn.predict 7,000 times is too slow
    features = customers.drop(columns=["customerID", "Churn"], errors="ignore")
    customers["risk"] = churn.model.predict_proba(
        churn._prepare(features))[:, 1].astype(float)
    con = sqlite3.connect(ROOT / "data" / "crm.db")
    with con:
        for table in ("customers", "tickets", "interactions"):
            con.execute(f"DROP TABLE IF EXISTS {table}")
        cols = ", ".join(
            f'"{c}" ' + ("TEXT PRIMARY KEY" if c == "customerID" else
                         "INTEGER" if customers[c].dtype.kind == "i" else
                         "REAL" if customers[c].dtype.kind == "f" else "TEXT")
            for c in customers.columns)
        con.execute(f"CREATE TABLE customers ({cols})")
        con.execute("CREATE TABLE tickets (id INTEGER PRIMARY KEY AUTOINCREMENT,"
                    " customerID TEXT, text TEXT, category TEXT, sentiment TEXT,"
                    " priority TEXT, status TEXT, created_at TEXT)")
        con.execute("CREATE TABLE interactions (id INTEGER PRIMARY KEY AUTOINCREMENT,"
                    " customerID TEXT, type TEXT, note TEXT, created_at TEXT)")
        customers.to_sql("customers", con, if_exists="append", index=False)
        ids = list(customers["customerID"])
        for text in pd.read_csv(ROOT / "data" / "tickets.csv")["text"]:
            r = analyze_ticket(text)
            day = date.today() - timedelta(days=random.randint(0, 89))
            con.execute("INSERT INTO tickets (customerID, text, category, sentiment,"
                        " priority, status, created_at) VALUES (?,?,?,?,?,?,?)",
                        (random.choice(ids), text, r["category"], r["sentiment"],
                         r["priority"], "open" if random.random() < 0.2 else "closed", str(day)))
        # sample history, including the highest-risk customers for the demo
        top = list(customers.nlargest(10, "risk")["customerID"])
        notes = {"purchase": ["Bought a data add-on", "Upgraded the internet plan",
                              "Added a TV package"],
                 "call": ["Asked about the bill", "Reported a slow connection",
                          "Asked about new offers"]}
        for customerID in top + random.sample(ids, 40):
            for kind, options in notes.items():
                day = date.today() - timedelta(days=random.randint(0, 89))
                con.execute("INSERT INTO interactions (customerID, type, note,"
                            " created_at) VALUES (?,?,?,?)",
                            (customerID, kind, random.choice(options), str(day)))
    con.close()
    print("Database ready:", len(customers), "customers")

if __name__ == "__main__":
    main()
