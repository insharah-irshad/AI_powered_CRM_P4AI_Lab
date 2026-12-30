
import streamlit as st
import style
from ml import churn
import services


# Fetch customers from SQLite — not telco.csv
df = services.get_customers().copy()

# Calculate revenue at risk using the database risk scores
df["revenue_at_risk"] = df["risk"] * df["MonthlyCharges"]

st.title("What-If Simulator")

st.metric(
    "Expected monthly revenue at risk (all customers)",
    f"${df['revenue_at_risk'].sum():,.0f}"
)

st.subheader("Who to save first")

st.dataframe(
    df.nlargest(10, "revenue_at_risk")[
        ["customerID", "MonthlyCharges", "risk", "revenue_at_risk"]
    ],
    hide_index=True
)

st.subheader("Try a retention offer")

cid = st.selectbox("Customer ID", df["customerID"].tolist())

customer = df[df["customerID"] == cid].iloc[0].to_dict()


def choose(label, field, options):
    current = customer[field]
    index = options.index(current) if current in options else 0

    return st.selectbox(
        label,
        options,
        index=index,
        key=f"{field}-{cid}"
    )


changed = dict(customer)

changed["Contract"] = choose(
    "Contract",
    "Contract",
    ["Month-to-month", "One year", "Two year"]
)

if customer["InternetService"] != "No":
    changed["TechSupport"] = choose(
        "Tech support",
        "TechSupport",
        ["No", "Yes"]
    )

    changed["OnlineSecurity"] = choose(
        "Online security",
        "OnlineSecurity",
        ["No", "Yes"]
    )

discount = st.slider(
    "Discount on monthly charges (%)",
    0, 50, 0,
    key=f"discount-{cid}"
)

changed["MonthlyCharges"] = (
    float(customer["MonthlyCharges"]) * (1 - discount / 100)
)

# Compare current and hypothetical churn risk
before, _ = churn.predict(customer)
after, _ = churn.predict(changed)

a, b = st.columns(2)

a.metric("Risk now", f"{before:.0%}")

b.metric(
    "Risk with offer",
    f"{after:.0%}",
    delta=f"{(after - before) * 100:+.0f} points",
    delta_color="inverse"
)

st.caption(
    "Model estimates based on past patterns. "
    "They do not prove an offer will work."
)

style.apply()
